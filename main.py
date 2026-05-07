import os
from flask import Flask, render_template, request, flash, redirect, url_for
from database import get_projects, get_db
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev-secret-key")

@app.route('/')
def index():
    projects_list = get_projects()
    return render_template('index.html', projects=projects_list)

@app.route('/contact', methods=['POST'])
def contact():
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')

    if not name or not email or not message:
        flash("Please fill all fields", "error")
        return redirect(url_for('index'))

    try:
        db = get_db()
        db["messages"].insert_one({
            "name": name,
            "email": email,
            "message": message
        })
        flash("Message sent successfully! ✦", "success")
    except Exception as e:
        print(f"Error: {e}")
        flash("Error sending message", "error")

    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)