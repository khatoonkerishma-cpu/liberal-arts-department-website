# Department of Liberal Arts – Official Website

**CHRIST (Deemed to be University), Bannerghatta Road Campus**

A full-stack Flask website developed for the Department of Liberal Arts.
The website is designed to be informative, modern, responsive, and useful for students, faculty, and visitors.

It provides academic information, faculty profiles, departmental activities, notices, student resources, and contact services.

---

## Features

* **Homepage** – Department introduction, quick navigation cards, pinned notices
* **Academics** – Programs offered, semester structure, learning outcomes, academic resources
* **Faculty** – HOD message, faculty profiles with photos, specializations, office hours
* **Student Activities** – Clubs, events, workshops, department initiatives
* **Gallery** – Department and campus event images
* **Opportunities** – Internship information, higher education paths, career options
* **Notices** – Searchable and filterable announcements (general, exam, event, circular)
* **Admissions** – Admission information for prospective students
* **Placements** – Alumni highlights and career development opportunities
* **Counselling & Hostel** – Student support resources
* **Contact** – Query form with validation and CSRF protection
* **FAQ** – Frequently asked questions about academics and department processes
* **Student Login** – Simple login validation system
* **Timetable** – Semester timetable access after login
* **Design** – Responsive layout with modern academic styling

---

## Tech Stack

* **Backend:** Python 3, Flask
* **Database:** SQLite (via SQLAlchemy)
* **Templates:** Jinja2
* **Front-end:** HTML5, CSS3, Vanilla JavaScript
* **Security:** Flask-WTF CSRF protection

---

## Setup

1. Clone or download the project.

2. Open terminal and go to the project folder.

3. Create a virtual environment (recommended):

```
python -m venv venv
```

4. Activate the virtual environment:

Windows

```
venv\Scripts\activate
```

Mac/Linux

```
source venv/bin/activate
```

5. Install required dependencies:

```
pip install -r requirements.txt
```

---

## Running the Application

After installing dependencies, run the Flask application:

```
python app.py
```

Open your browser and go to:

```
http://127.0.0.1:5000
```

The website will start running locally.

---

## Project Structure

```
liberal_arts_website/
│
├── app.py                # Main Flask application
├── templates/            # HTML templates (Jinja2)
├── static/
│   ├── css/              # Stylesheets
│   ├── js/               # JavaScript files
│   └── images/           # Images used in the website
│
├── database.db           # SQLite database
├── README.md             # Project documentation
```

---

## Contributors

* N Roshini Reddy
* Malaika Noorani 
* Kerishma Khatoon 

---

## License

This project was developed for academic purposes for the Department of Liberal Arts, CHRIST (Deemed to be University).
