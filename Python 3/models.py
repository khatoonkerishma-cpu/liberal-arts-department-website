"""Database models for Department of Liberal Arts website."""

from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


# ---------------------------------------------------
# NOTICE MODEL
# ---------------------------------------------------

class Notice(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200), nullable=False)

    content = db.Column(db.Text, nullable=False)

    category = db.Column(db.String(50))

    published_at = db.Column(db.DateTime, default=datetime.utcnow)

    is_pinned = db.Column(db.Boolean, default=False)


# ---------------------------------------------------
# FACULTY MODEL
# ---------------------------------------------------

class Faculty(db.Model):
    """Faculty profile."""

    __tablename__ = "faculty"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    designation = db.Column(db.String(100), nullable=False)

    photo_url = db.Column(db.String(255), nullable=True)
    email = db.Column(db.String(120), nullable=True)
    office_hours = db.Column(db.String(200), nullable=True)

    specialization = db.Column(db.String(300), nullable=True)
    research_interests = db.Column(db.Text, nullable=True)
    publications = db.Column(db.Text, nullable=True)

    bio = db.Column(db.Text, nullable=True)

    order = db.Column(db.Integer, default=0)
    is_hod = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f"<Faculty {self.name}>"


# ---------------------------------------------------
# CONTACT QUERY MODEL
# ---------------------------------------------------

class ContactQuery(db.Model):
    """Contact form submissions."""

    __tablename__ = "contact_queries"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)

    subject = db.Column(db.String(200), nullable=False)
    message = db.Column(db.Text, nullable=False)

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    status = db.Column(
        db.String(20),
        default="new"
    )

    def __repr__(self):
        return f"<ContactQuery {self.subject}>"


# ---------------------------------------------------
# FAQ MODEL
# ---------------------------------------------------

class FAQ(db.Model):
    """Frequently asked questions."""

    __tablename__ = "faqs"

    id = db.Column(db.Integer, primary_key=True)

    question = db.Column(db.String(500), nullable=False)
    answer = db.Column(db.Text, nullable=False)

    category = db.Column(
        db.String(50),
        default="general"
    )

    order = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f"<FAQ {self.question[:30]}...>"


# ---------------------------------------------------
# EVENT MODEL
# ---------------------------------------------------

class Event(db.Model):
    """Events, workshops, conferences."""

    __tablename__ = "events"

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)

    event_date = db.Column(db.Date, nullable=False)
    event_time = db.Column(db.String(50), nullable=True)

    venue = db.Column(db.String(200), nullable=True)
    image_url = db.Column(db.String(255), nullable=True)

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    def __repr__(self):
        return f"<Event {self.title}>"


# ---------------------------------------------------


