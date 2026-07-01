from flask import Flask, render_template
from threading import Thread

from config import Config
from database import db
from models.models import *
from watchers.file_watcher import start_watcher
from routes.api import api

api = Blueprint("api", __name__)


@api.route("/api/events")
def events():

    rows = (
        Event.query
        .order_by(Event.id.desc())
        .limit(50)
        .all()
    )

    output = []

    for row in rows:

        output.append({

            "time": row.timestamp,

            "event": row.event_type,

            "tg": row.talkgroup,

            "alias": row.talkgroup_name,

            "rid": row.radio_id,

            "freq": row.frequency,

            "enc": row.encrypted

        })

    return jsonify(output)