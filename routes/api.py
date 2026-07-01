from flask import Blueprint, jsonify, request
from sqlalchemy import func

from models.models import Event, Radio

api = Blueprint("api", __name__)


@api.route("/api/events")
def get_events():

    after = request.args.get("after", type=int)

    if after is not None:

        events = (
            Event.query
            .filter(Event.id > after)
            .order_by(Event.id.asc())
            .limit(500)
            .all()
        )

    else:

        events = (
            Event.query
            .order_by(Event.id.desc())
            .limit(500)
            .all()
        )

    return jsonify([
        {
            "id": e.id,
            "timestamp": e.timestamp,
            "event_type": e.event_type,
            "talkgroup": e.talkgroup,
            "talkgroup_name": e.talkgroup_name,
            "radio_id": e.radio_id,
            "frequency": e.frequency,
            "channel": e.channel,
            "encrypted": e.encrypted
        }
        for e in events
    ])


@api.route("/api/stats")
def get_stats():

    return jsonify({

        "total_events": Event.query.count(),

        "encrypted":
            Event.query.filter_by(
                encrypted=True
            ).count(),

        "group_calls":
            Event.query.filter_by(
                event_type="Group Call"
            ).count(),

        "registrations":
            Event.query.filter_by(
                event_type="Registration"
            ).count(),

        "active_radios":
            Radio.query.count(),

        "active_talkgroups":
            Event.query
            .filter(Event.talkgroup != None)
            .distinct(Event.talkgroup)
            .count()

    })


@api.route("/api/radios")
def get_radios():

    radios = (
        Radio.query
        .order_by(Radio.last_seen.desc())
        .limit(200)
        .all()
    )

    return jsonify([
        {
            "radio_id": r.radio_id,
            "alias": r.alias,
            "status": r.status,
            "last_seen": r.last_seen,
            "talkgroup": r.current_talkgroup,
            "talkgroup_name": r.current_talkgroup_name,
            "frequency": r.current_frequency,
            "channel": r.current_channel,
            "total_calls": r.total_calls,
            "encrypted_calls": r.encrypted_calls,
            "registrations": r.registrations
        }
        for r in radios
    ])


@api.route("/api/radio/<radio_id>")
def get_radio(radio_id):

    radio = Radio.query.filter_by(
        radio_id=radio_id
    ).first()

    if radio is None:
        return jsonify({"error": "Radio not found"}), 404

    return jsonify({

        "radio_id": radio.radio_id,
        "alias": radio.alias,
        "status": radio.status,
        "first_seen": radio.first_seen,
        "last_seen": radio.last_seen,
        "talkgroup": radio.current_talkgroup,
        "talkgroup_name": radio.current_talkgroup_name,
        "frequency": radio.current_frequency,
        "channel": radio.current_channel,
        "last_event": radio.last_event,
        "total_calls": radio.total_calls,
        "encrypted_calls": radio.encrypted_calls,
        "registrations": radio.registrations

    })


@api.route("/api/radio/<radio_id>/history")
def get_radio_history(radio_id):

    history = (
        Event.query
        .filter_by(radio_id=radio_id)
        .order_by(Event.id.desc())
        .limit(100)
        .all()
    )

    return jsonify([
        {
            "timestamp": e.timestamp,
            "event_type": e.event_type,
            "talkgroup": e.talkgroup,
            "talkgroup_name": e.talkgroup_name,
            "frequency": e.frequency,
            "channel": e.channel,
            "encrypted": e.encrypted
        }
        for e in history
    ])


@api.route("/api/talkgroups")
def get_talkgroups():

    rows = (
        Event.query.with_entities(
            Event.talkgroup,
            Event.talkgroup_name,
            func.count(Event.id).label("calls")
        )
        .filter(Event.talkgroup != None)
        .group_by(
            Event.talkgroup,
            Event.talkgroup_name
        )
        .order_by(func.count(Event.id).desc())
        .limit(25)
        .all()
    )

    return jsonify([
        {
            "talkgroup": tg,
            "name": name,
            "calls": calls
        }
        for tg, name, calls in rows
    ])


@api.route("/api/frequencies")
def get_frequencies():

    rows = (
        Event.query.with_entities(
            Event.frequency,
            func.count(Event.id).label("calls")
        )
        .filter(Event.frequency != None)
        .group_by(Event.frequency)
        .order_by(func.count(Event.id).desc())
        .limit(20)
        .all()
    )

    return jsonify([
        {
            "frequency": freq,
            "calls": calls
        }
        for freq, calls in rows
    ])