from database import db


class Radio(db.Model):
    __tablename__ = "radios"

    id = db.Column(db.Integer, primary_key=True)

    radio_id = db.Column(db.String(30), unique=True, nullable=False)

    alias = db.Column(db.String(100), default="")

    first_seen = db.Column(db.String(30), default="")

    last_seen = db.Column(db.String(30), default="")

    current_talkgroup = db.Column(db.Integer)

    current_talkgroup_name = db.Column(db.String(150))

    current_frequency = db.Column(db.String(20))

    current_channel = db.Column(db.String(20))

    last_event = db.Column(db.String(50))

    encrypted_calls = db.Column(db.Integer, default=0)

    total_calls = db.Column(db.Integer, default=0)

    registrations = db.Column(db.Integer, default=0)

    status = db.Column(db.String(20), default="Offline")


class Talkgroup(db.Model):
    __tablename__ = "talkgroups"

    id = db.Column(db.Integer, primary_key=True)

    tgid = db.Column(db.Integer, unique=True, nullable=False)

    alias = db.Column(db.String(100), default="")

    priority = db.Column(db.Integer, default=0)

    count = db.Column(db.Integer, default=0)


class Site(db.Model):
    __tablename__ = "sites"

    id = db.Column(db.Integer, primary_key=True)

    site_number = db.Column(db.String(20))

    rfss = db.Column(db.String(20))

    nac = db.Column(db.String(20))

    control_channel = db.Column(db.String(20))


class Frequency(db.Model):
    __tablename__ = "frequencies"

    id = db.Column(db.Integer, primary_key=True)

    frequency = db.Column(db.String(20))

    channel = db.Column(db.String(20))

    usage = db.Column(db.String(30))


class Event(db.Model):
    __tablename__ = "events"

    id = db.Column(db.Integer, primary_key=True)

    timestamp = db.Column(db.String(25))

    frequency = db.Column(db.String(20))

    nac = db.Column(db.String(10))

    event_type = db.Column(db.String(50))

    talkgroup = db.Column(db.Integer)

    talkgroup_name = db.Column(db.String(150))

    radio_id = db.Column(db.String(30))

    channel = db.Column(db.String(30))

    encrypted = db.Column(db.Boolean, default=False)

    duration = db.Column(db.String(20))

    raw_line = db.Column(db.Text)