from flask import Blueprint, jsonify
from sqlalchemy import func

from database import db
from models.models import Event

radios = Blueprint("radios", __name__)


@radios.route("/api/radios")
def get_radios():

    latest = (
        db.session.query(
            Event.radio_id,
            func.max(Event.id).label("latest_id")
        )
        .filter(Event.radio_id != None)
        .group_by(Event.radio_id)
        .subquery()
    )

    results = (
        db.session.query(Event)
        .join(latest, Event.id == latest.c.latest_id)
        .order_by(Event.id.desc())
        .all()
    )

    return jsonify([
        {
            "radio_id": r.radio_id,
            "talkgroup": r.talkgroup,
            "talkgroup_name": r.talkgroup_name,
            "event_type": r.event_type,
            "frequency": r.frequency,
            "channel": r.channel,
            "timestamp": r.timestamp
        }
        for r in results
    ])