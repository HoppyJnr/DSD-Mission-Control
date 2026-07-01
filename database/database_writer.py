import time
from sqlalchemy.exc import OperationalError

from database import db
from models.models import Event
from services.event_queue import event_queue


def database_writer(app):

    with app.app_context():

        print("===================================")
        print(" Database Writer Started")
        print("===================================")

        while True:

            data = event_queue.get()

            print(
                f"Writing: {data['event_type']}  "
                f"TG={data['talkgroup']}  "
                f"RID={data['radio_id']}"
            )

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

                print("✓ Saved to database")

            except OperationalError as e:

                db.session.rollback()
                print("SQLite Error:", e)
                time.sleep(0.1)

            except Exception as e:

                db.session.rollback()
                print("Database Error:", e)

            finally:

                event_queue.task_done()