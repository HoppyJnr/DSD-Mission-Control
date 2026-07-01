from database import db
from models.models import Event
from sqlalchemy.exc import OperationalError


def save_event(data):
    try:
        event = Event(
            timestamp=data["timestamp"],
            frequency=data["frequency"],
            nac=data["nac"],
            event_type=data["event_type"],
            talkgroup=data["talkgroup"],
            talkgroup_name=data["talkgroup_name"],
            radio_id=data["radio_id"],
            channel=data["channel"],
            encrypted=data["encrypted"],
            duration=data["duration"],
            raw_line=data["raw_line"]
        )

        db.session.add(event)
        db.session.commit()

    except OperationalError:
        db.session.rollback()

    except Exception as e:
        db.session.rollback()
        print(e)