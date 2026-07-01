from flask import Flask, render_template
from threading import Thread

from config import Config
from database import db

from models.models import *
from routes.api import api

from watchers.file_watcher import start_watcher
from services.database_writer import database_writer

app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)

app.register_blueprint(api)


@app.route("/")
def dashboard():
    return render_template("dashboard.html")


def start_background_services():

    watcher = Thread(
        target=start_watcher,
        daemon=True
    )

    writer = Thread(
        target=database_writer,
        args=(app,),
        daemon=True
    )

    watcher.start()
    writer.start()


with app.app_context():
    db.create_all()

start_background_services()


if __name__ == "__main__":
    app.run(
        debug=True,
        use_reloader=False
    )