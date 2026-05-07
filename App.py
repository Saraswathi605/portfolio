import os
from flask import Flask, render_template, request, flash, redirect, url_for
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ConfigurationError
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev-secret-key")

def get_db():
    uri = os.getenv("MONGO_URI")
    if not uri:
        return None
    try:
        client = MongoClient(uri, serverSelectionTimeoutMS=5000)
        return client["portfolio_db"]
    except:
        return None

def get_projects_data():
    db = get_db()
    if db is None:
        return _fallback_projects()
    try:
        projects = list(db["projects"].find().sort([("pinned", -1), ("year", -1)]))
        return projects if projects else _fallback_projects()
    except:
        return _fallback_projects()

def _fallback_projects():
    return [
        {
            "title": "Portfolio Project",
            "description": "Database connection pending. Showing fallback project.",
            "tags": ["Python", "Flask"],
            "link": "#",
            "pinned": True,
            "year": 2024,
        }
    ]

@app.route('/')
def index():
    projects_list = get_projects_data()
    return render_template('index.html', projects=projects_list)

@app.route('/contact', methods=['POST'])
def contact():
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')

    if not name or not email or not message:
        flash("Please fill all fields", "error")
        return redirect(url_for('index'))

    db = get_db()
    if db is not None:
        try:
            db["messages"].insert_one({
                "name": name,
                "email": email,
                "message": message
            })
            flash("Message sent successfully! ✦", "success")
        except:
            flash("Error saving message", "error")
    else:
        flash("Database not connected", "error")

    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)