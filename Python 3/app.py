"""
Department of Liberal Arts – CHRIST (Deemed to be University), BGR Campus
Flask Application
"""

from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_wtf.csrf import CSRFProtect

from config import Config, INSTANCE_PATH
from models import db, Notice, Faculty, ContactQuery, FAQ, Event

# ---------------- APP SETUP ----------------

app = Flask(__name__, template_folder="liberal_arts_website/templates")
app.config.from_object(Config)

CSRFProtect(app)

INSTANCE_PATH.mkdir(parents=True, exist_ok=True)
Config.UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)

db.init_app(app)

with app.app_context():
    db.create_all()


# ---------------- HOME PAGE ----------------

@app.route("/")
def index():

    notices = (
        Notice.query
        .filter_by(is_pinned=True)
        .order_by(Notice.published_at.desc())
        .limit(3)
        .all()
    )

    return render_template(
        "index.html",
        pinned_notices=notices
    )


# ---------------- ACADEMICS ----------------

@app.route("/academics")
def academics():
    return render_template("academics.html")


# ---------------- FACULTY ----------------

@app.route("/faculty")
def faculty():

    hod = Faculty.query.filter_by(is_hod=True).first()

    faculty_list = (
        Faculty.query
        .filter_by(is_hod=False)
        .order_by(Faculty.order, Faculty.name)
        .all()
    )

    return render_template("faculty.html", hod=hod, faculty_list=faculty_list)


# ---------------- ACTIVITIES ----------------

@app.route("/activities")
def activities():

    events = Event.query.order_by(Event.event_date.asc()).limit(6).all()

    return render_template("activities.html", events=events)


# ---------------- OPPORTUNITIES ----------------

@app.route("/opportunities")
def opportunities():
    return render_template("opportunities.html")


# ---------------- NOTICES ----------------
@app.route("/notices")
def notices():

    category = request.args.get("category")
    search_query = request.args.get("q")

    query = Notice.query

    # CATEGORY FILTER
    if category:
        query = query.filter(Notice.category.ilike(category))

    # SEARCH
    if search_query:
        query = query.filter(
            Notice.title.ilike(f"%{search_query}%") |
            Notice.content.ilike(f"%{search_query}%")
        )

    notices = query.order_by(
        Notice.is_pinned.desc(),
        Notice.published_at.desc()
    ).all()

    return render_template(
        "notices.html",
        notices=notices,
        current_category=category,
        search_query=search_query
    )

# ---------------- CONTACT ----------------

@app.route("/contact", methods=["GET", "POST"])
def contact():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        subject = request.form.get("subject", "").strip()
        message = request.form.get("message", "").strip()

        if not all([name, email, subject, message]):
            flash("Please fill all required fields.", "error")
            return redirect(url_for("contact"))

        query = ContactQuery(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        db.session.add(query)
        db.session.commit()

        flash("Your message has been sent successfully.", "success")

        return redirect(url_for("contact"))

    return render_template("contact.html")


# ---------------- FAQ ----------------

@app.route("/faq")
def faq():

    faqs = FAQ.query.order_by(
        FAQ.category,
        FAQ.order,
        FAQ.id
    ).all()

    return render_template("faq.html", faqs=faqs)


# ---------------- SEARCH ----------------

@app.route("/search")
def search():

    q = request.args.get("q", "").strip().lower()

    if not q:
        return redirect(url_for("index"))

    pages = {
        "home": "index",
        "academics": "academics",
        "activities": "activities",
        "faculty": "faculty",
        "opportunities": "opportunities",
        "faq": "faq",
        "contact": "contact",
        "admissions": "admissions",
        "placements": "placements",
        "counselling": "counselling",
        "hostel": "hostel",
        "login": "student_login"
    }

    if q in pages:
        return redirect(url_for(pages[q]))

    return render_template("search_results.html", query=q)


# ---------------- STUDENT LOGIN ----------------

@app.route("/student-login", methods=["GET", "POST"])
def student_login():

    if request.method == "POST":

        username = request.form.get("username")
        register_number = request.form.get("password")

        # validation
        if not register_number.startswith("25") or len(register_number) != 7:
            flash("Invalid register number. Must start with 25 and be 7 digits.", "error")
            return redirect(url_for("student_login"))

        session["student_name"] = username
        session["student_reg"] = register_number

        flash("Login successful!", "success")

        return redirect(url_for("timetable"))

    return render_template("student_login.html")



# ---------------- TIMETABLE ----------------

@app.route("/timetable")
def timetable():

    if "student_reg" not in session:
        return redirect(url_for("student_login"))

    return render_template("timetable.html")


# ---------------- LOGOUT ----------------

@app.route("/logout")
def logout():

    session.clear()

    flash("Logged out successfully.", "success")

    return redirect(url_for("index"))

# ---------------- GALLERY ----------------

@app.route("/gallery")
def gallery():
    return render_template("gallery.html")
# ---------------- EXTRA PAGES ----------------

@app.route("/admissions")
def admissions():
    return render_template("admissions.html")


@app.route("/placements")
def placements():
    return render_template("placements.html")


@app.route("/counselling")
def counselling():
    return render_template("counselling.html")


@app.route("/hostel")
def hostel():
    return render_template("hostel.html")


# ---------------- GLOBAL VARIABLES ----------------

@app.context_processor
def inject_globals():
    return {"current_year": datetime.utcnow().year}


# ---------------- RUN APP ----------------

if __name__ == "__main__":
    app.run(debug=True, port=5000)