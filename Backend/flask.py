
from flask import (
    Flask,
    request,
    make_response,
    render_template_string,
    redirect,
    url_for,
    flash,
    get_flashed_messages
)

app = Flask(__name__)

# Secret key required for sessions and flash messages
app.secret_key = "your-secret-key"


# Home page
@app.route('/')
def home():

    return """
    <h1>Welcome to Flask Forms</h1>

    <a href="/register">Register</a><br>
    <a href="/request-info">Request Information</a><br>
    <a href="/response">Custom Response</a>
    """


# Display incoming request information
@app.route('/request-info')
def request_info():

    method = request.method
    url = request.url
    path = request.path

    return f"""
    <h1>Request Information</h1>
    <p>Method: {method}</p>
    <p>URL: {url}</p>
    <p>Path: {path}</p>
    """


# Registration form using GET and POST
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        # Get submitted form data
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        age = request.form.get('age', '').strip()

        # Validate form data
        if not name:
            flash("Name is required.", "error")
            return redirect(url_for('register'))

        if not email:
            flash("Email is required.", "error")
            return redirect(url_for('register'))

        if not age:
            flash("Age is required.", "error")
            return redirect(url_for('register'))

        try:
            age = int(age)
        except ValueError:
            flash("Please enter a valid age.", "error")
            return redirect(url_for('register'))

        if age < 18:
            flash("You must be at least 18 years old.", "error")
            return redirect(url_for('register'))

        # Display success message
        flash("Your registration has been submitted successfully!", "success")

        return redirect(url_for('register'))

    # Display registration form
    messages = get_flashed_messages(with_categories=True)

    return render_template_string("""
        <h1>Registration Form</h1>

        {% for category, message in messages %}
            <p style="color: {{ 'green' if category == 'success' else 'red' }}">
                {{ message }}
            </p>
        {% endfor %}

        <form method="POST">

            <label>Full Name:</label><br>
            <input type="text" name="name"><br><br>

            <label>Email:</label><br>
            <input type="email" name="email"><br><br>

            <label>Age:</label><br>
            <input type="number" name="age"><br><br>

            <button type="submit">Register</button>

        </form>

        <br>
        <a href="/">Back to Home</a>

    """, messages=messages)


# Custom Flask response
@app.route('/response')
def custom_response():

    response = make_response("Welcome to Flask Forms", 200)

    response.headers["X-App-Name"] = "Flask Forms"

    return response


if __name__ == '__main__':
    app.run(debug=True)
