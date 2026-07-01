let lastEventId = 0;
let allEvents = [];

let seenRadios = new Set();
let seenTalkgroups = new Set();

function updateClock() {
    document.getElementById("clock").innerText =
        new Date().toLocaleTimeString();
}

function showAlert(title, text, colour = "#2ea043") {

    const alerts = document.getElementById("alerts");

    if (!alerts) return;

    const card = document.createElement("div");

    card.className = "radioCard";
    card.style.borderLeft = "5px solid " + colour;

    card.innerHTML = `
        <div style="font-weight:bold">${title}</div>
        <div>${text}</div>
    `;

    alerts.prepend(card);

    while (alerts.children.length > 8)
        alerts.removeChild(alerts.lastChild);

    setTimeout(() => {

        if (card.parentNode)
            card.remove();

    }, 5000);
}

async function loadStats() {

    const r = await fetch("/api/stats");
    const s = await r.json();

    total_events.innerText = s.total_events;
    active_radios.innerText = s.active_radios;
    active_talkgroups.innerText = s.active_talkgroups;
    encrypted.innerText = s.encrypted;
    registrations.innerText = s.registrations;
}

async function loadEvents() {

    const r = await fetch(`/api/events?after=${lastEventId}`);

    const events = await r.json();

    if (events.length === 0)
        return;

    events.forEach(e => {

        if (e.id > lastEventId)
            lastEventId = e.id;

        allEvents.unshift(e);

    });

    if (allEvents.length > 500)
        allEvents = allEvents.slice(0, 500);

    renderEvents();
}

function renderEvents() {

    const filter =
        document.getElementById("searchBox")
            .value
            .toLowerCase();

    let html = "";

    allEvents.forEach(e => {

        const text = (
            `${e.timestamp} ${e.event_type} ${e.talkgroup}
             ${e.talkgroup_name} ${e.radio_id}
             ${e.frequency} ${e.channel}`
        ).toLowerCase();

        if (!text.includes(filter))
            return;

        let cls = "";

        if (e.event_type === "Encrypted Group Call")
            cls = "encrypted";
        else if (e.event_type === "Group Call")
            cls = "group";
        else if (e.event_type === "Registration")
            cls = "registration";

        html += `
<tr>
<td>${e.timestamp ?? ""}</td>
<td class="${cls}">${e.event_type ?? ""}</td>
<td>${e.talkgroup ?? ""}</td>
<td>${e.talkgroup_name ?? ""}</td>
<td>${e.radio_id ?? ""}</td>
<td>${e.frequency ?? ""}</td>
<td>${e.channel ?? ""}</td>
</tr>
`;
    });

    document.getElementById("events").innerHTML = html;
}

async function loadRadios() {

    const r = await fetch("/api/radios");

    const radios = await r.json();

    let html = "";

    radios.forEach(radio => {

        if (!seenRadios.has(radio.radio_id)) {

            seenRadios.add(radio.radio_id);

            showAlert(
                "🟢 New Radio",
                `RID ${radio.radio_id}`,
                "#2ea043"
            );
        }

        html += `
<div class="radioCard">

<div class="radioTitle">
RID ${radio.radio_id}
</div>

<div class="radioTG">
TG ${radio.talkgroup}
</div>

<div>
${radio.talkgroup_name ?? ""}
</div>

</div>
`;
    });

    document.getElementById("radioList").innerHTML = html;
}

async function loadTalkgroups() {

    const r = await fetch("/api/talkgroups");

    const list = await r.json();

    let html = "";

    list.forEach(tg => {

        if (!seenTalkgroups.has(tg.talkgroup)) {

            seenTalkgroups.add(tg.talkgroup);

            showAlert(
                "🟠 New Talkgroup",
                `TG ${tg.talkgroup}`,
                "orange"
            );
        }

        html += `
<div class="tgCard">

<div class="tgTitle">
TG ${tg.talkgroup}
</div>

<div>
${tg.name ?? ""}
</div>

<div class="tgCalls">
${tg.calls} Calls
</div>

</div>
`;
    });

    document.getElementById("talkgroupList").innerHTML = html;
}

async function loadFrequencies() {

    const r = await fetch("/api/frequencies");

    const freqs = await r.json();

    let html = "";

    let max = 1;

    freqs.forEach(f => {

        if (f.calls > max)
            max = f.calls;

    });

    freqs.forEach(f => {

        const width = (f.calls / max) * 100;

        html += `

<div class="freqCard">

<div class="freqTitle">

${f.frequency} MHz

</div>

<div>

${f.calls} Calls

</div>

<div class="freqBar">

<div
class="freqFill"
style="width:${width}%">

</div>

</div>

</div>

`;

    });

    document.getElementById("frequencyList").innerHTML = html;
}

async function refresh() {

    await loadEvents();

    loadStats();

    loadRadios();

    loadTalkgroups();

    loadFrequencies();
}

updateClock();

setInterval(updateClock, 1000);

refresh();

setInterval(refresh, 1000);