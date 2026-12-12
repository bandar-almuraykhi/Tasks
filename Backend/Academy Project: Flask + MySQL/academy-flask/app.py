# Import Flask Components
from flask import Flask, render_template, request, url_for, redirect, flash, jsonify, abort

# Import MySQL Connector
import mysql.connector

# Create a Flask Application
app = Flask(__name__)

# Configure Secret Key
app.secret_key = "academy-secret-key"

# Create Database Connection
def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="2004",
        database="academy_db"
    )

# Home Route - Retrieve All Courses
@app.route("/")
def home():

    # Connect to Database
    db = get_db()
    cursor = db.cursor(dictionary=True)

    # Retrieve All Courses
    cursor.execute("SELECT * FROM courses ORDER BY id")
    courses = cursor.fetchall()

    # Close Database Connection
    cursor.close()
    db.close()

    # Render Home Page with Courses
    return render_template("index.html", courses=courses)

# Course Details Route - Retrieve a Specific Course
@app.route("/course/<int:course_id>")
def course_details(course_id):

    # Connect to Database
    db = get_db()
    cursor = db.cursor(dictionary=True)

    # Retrieve Course by ID
    cursor.execute("SELECT * FROM courses WHERE id = %s", (course_id,))
    course = cursor.fetchone()

    # Close Database Connection
    cursor.close()
    db.close()

    # Return 404 if Course Does Not Exist
    if course is None:
        abort(404)

    # Render Course Details Page
    return render_template("course.html", course=course)

# Registration Route - Handle Form Submission
@app.route("/register", methods=["POST"])
def register():

    # Get Submitted Form Data
    name = request.form.get("name")
    email = request.form.get("email")
    course = request.form.get("course")

    # Validate Required Fields
    if not name or not name.strip() or not email or not email.strip():
        flash("Name and email are required.", "error")
        return redirect(url_for("home"))    

    # Connect to Database
    db = get_db()
    cursor = db.cursor()

    # Insert Registration into Database
    cursor.execute(
        "INSERT INTO registrations (name, email, course_name) VALUES (%s, %s, %s)",
        (name, email, course)
    )

    # Save Changes
    db.commit()

    # Close Database Connection
    cursor.close()
    db.close()

    # Display Success Message
    flash("Thank you for registering!", "success")

    # Redirect to Home Page
    return redirect(url_for("home"))

# Admin Route - Retrieve All Registrations
@app.route("/admin")
def admin():

    # Connect to Database
    db = get_db()
    cursor = db.cursor(dictionary=True)

    # Retrieve Registrations from Newest to Oldest
    cursor.execute("SELECT * FROM registrations ORDER BY id DESC")
    registrations = cursor.fetchall()

    # Close Database Connection
    cursor.close()
    db.close()

    # Render Admin Page with Registrations
    return render_template("admin.html", registrations=registrations)

# REST API Route - Retrieve All Courses as JSON
@app.route("/api/courses", methods=["GET"])
def api_courses():

    # Connect to Database
    db = get_db()
    cursor = db.cursor(dictionary=True)

    # Retrieve All Courses
    cursor.execute("SELECT * FROM courses ORDER BY id")
    courses = cursor.fetchall()

    # Close Database Connection
    cursor.close()
    db.close()

    # Return Courses as JSON
    return jsonify(courses), 200

# Custom 404 Error Handler
@app.errorhandler(404)
def page_not_found(error):

    # Render Custom 404 Page
    return render_template("404.html"), 404
