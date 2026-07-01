import time
from sqlalchemy.exc import OperationalError

from database import db
from models.models import Event, Radio
from services.event_queue import event_queue


def database_writer(app):

    with app.app_context():

        print("===================================")
        print(" Database Writer Started")
        print("===================================")

        while True:

            data = event_queue.get()

            try:

                #
                # Save Event
                #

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

                #
                # Ignore events without a Radio ID
                #

                if data["radio_id"]:

                    radio = Radio.query.filter_by(
                        radio_id=data["radio_id"]
                    ).first()

                    #
                    # First time we've ever seen this radio
                    #

                    if radio is None:

                        radio = Radio(

                            radio_id=data["radio_id"],

                            first_seen=data["timestamp"],

                            last_seen=data["timestamp"],

                            current_talkgroup=data["talkgroup"],

                            current_talkgroup_name=data["talkgroup_name"],

                            current_frequency=data["frequency"],

                            current_channel=data["channel"],

                            last_event=data["event_type"],

                            encrypted_calls=1 if data["encrypted"] else 0,

                            total_calls=1,

                            registrations=1 if data["event_type"] == "Registration" else 0,

                            status="Active"

                        )

                        db.session.add(radio)

                    #
                    # Existing radio
                    #

                    else:

                        radio.last_seen = data["timestamp"]

                        radio.current_talkgroup = data["talkgroup"]

                        radio.current_talkgroup_name = data["talkgroup_name"]

                        radio.current_frequency = data["frequency"]

                        radio.current_channel = data["channel"]

                        radio.last_event = data["event_type"]

                        radio.status = "Active"

                        radio.total_calls += 1

                        if data["encrypted"]:
                            radio.encrypted_calls += 1

                        if data["event_type"] == "Registration":
                            radio.registrations += 1

                db.session.commit()

            except OperationalError as e:

                db.session.rollback()

                print("SQLite Error:", e)

                time.sleep(0.1)

            except Exception as e:

                db.session.rollback()

                print("Database Error:", e)

            finally:

                event_queue.task_done()