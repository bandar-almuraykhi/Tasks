# Import Flask Components
from flask import Flask, request, url_for, redirect

# Create a Flask Application
app = Flask(__name__)

# Home Route with Navigation Links
@app.route("/")
def home():
    return f"""
        <h1>Home Page</h1>

        <ul>
            <li><a href="{url_for('about')}">About</a></li>
            <li><a href="{url_for('courses')}">Courses</a></li>
            <li><a href="{url_for('user', name='Bandar')}">User</a></li>
            <li><a href="{url_for('course', course_id=3)}">Course 3</a></li>
            <li><a href="{url_for('search', q='flask')}">Search</a></li>
            <li><a href="{url_for('contact')}">Contact</a></li>
        </ul>
    """

# About Route
@app.route("/about")
def about():
    return "About Page"

# Courses Route
@app.route("/courses")
def courses():
    return "Courses Page"

# Dynamic User Route
@app.route("/user/<name>")
def user(name):
    return f"Hello, {name}!"

# Dynamic Course Route with Integer Parameter
@app.route("/course/<int:course_id>")
def course(course_id):
    return f"You are viewing course number {course_id}"

# Search Route with Query Parameters
@app.route("/search")
def search():
    word = request.args.get("q")

    if word:
        return f"You searched for: {word}"
    else:
        return "Please enter a search word"

# Contact Route with GET and POST Methods
@app.route("/contact", methods=["GET", "POST"])
def contact():

    # Handle POST Request
    if request.method == "POST":
        name = request.form.get("name")
        return f"Thank you, {name}! We will contact you soon."

    # Handle GET Request
    return """
        <h1>Contact Page</h1>

        <form method="post">
            <label>Name:</label>
            <input type="text" name="name" required>
            <button type="submit">Submit</button>
        </form>
    """

# Redirect to the Home Page
@app.route("/home")
def redirect_home():
    return redirect(url_for("home"))

# Custom 404 Error Page
@app.errorhandler(404)
def page_not_found(error):
    return f"""
        <h1>404 - Page Not Found</h1>

        <p>Sorry, the page you are looking for does not exist.</p>

        <a href="{url_for('home')}">Back to Home</a>
    """, 404
