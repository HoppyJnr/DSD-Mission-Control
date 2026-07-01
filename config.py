import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = "dsd-mission-control"

    SQLALCHEMY_DATABASE_URI = \
        "sqlite:///" + os.path.join(BASE_DIR, "database", "mission.db")

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    DSD_FOLDER = r"C:\Users\User\Desktop\DSDPlus - PSN"