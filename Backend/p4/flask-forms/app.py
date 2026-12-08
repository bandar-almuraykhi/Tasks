# Import Flask Components
from flask import Flask, request, make_response, flash, get_flashed_messages, redirect, url_for
from markupsafe import escape


# Create a Flask Application
app = Flask(__name__)

# Configure Secret Key
app.secret_key = "your-secret-key"

# Registration Route
@app.route("/register", methods=["GET", "POST"])
def register():
    # Handle POST Request
    if request.method == "POST":

        # Get Submitted Form Data
        full_name = request.form.get("full_name")
        email = request.form.get("email")
        age = request.form.get("age")

        # Validate Full Name
        if not full_name or not full_name.strip():
            flash("Full name is required.", "error")
            return redirect(url_for("register"))

        # Validate Email
        if not email or not email.strip():
            flash("Email is required.", "error")
            return redirect(url_for("register"))

        # Validate Age
        if not age:
            flash("Age is required.", "error")
            return redirect(url_for("register"))

        # Convert Age to Integer
        try:
            age = int(age)
        except ValueError:
            flash("Age must be a valid number.", "error")
            return redirect(url_for("register"))

        # Check Minimum Age
        if age < 18:
            flash("Age must be at least 18.", "error")
            return redirect(url_for("register"))

        # Success Flash Message
        flash("Your registration has been submitted successfully!", "success")

        # Display Submitted Information
        flash(
            f"Registration successful! Name: {full_name}, Email: {email}, Age: {age}",
            "success"
        )

        return redirect(url_for("register"))

        # Get Flash Messages
    messages = get_flashed_messages(with_categories=True)

    # Generate Messages HTML
    messages_html = ""

    for category, message in messages:

        if category == "success":
            color = "green"
        else:
            color = "red"

        messages_html += f'<p style="color: {color};">{escape(message)}</p>'

    # Display Registration Form
    return f"""
        <h1>Registration Form</h1>

        {messages_html}

        <form method="POST">

            <label>Full Name:</label>
            <input type="text" name="full_name">
            <br><br>

            <label>Email:</label>
            <input type="email" name="email">
            <br><br>

            <label>Age:</label>
            <input type="number" name="age">
            <br><br>

            <button type="submit">Submit</button>

        </form>
    """

# Custom Response Route
@app.route("/response")
def custom_response():

    # Create a Custom Response
    response = make_response("This is a custom Flask response.", 200)

    # Add a Custom Response Header
    response.headers["X-App-Name"] = "Flask Forms"

    # Return the Response
    return response
