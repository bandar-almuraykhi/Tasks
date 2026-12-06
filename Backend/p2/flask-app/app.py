# Import Flask
from flask import Flask

# Create a Flask Application
app = Flask(__name__)

# Home Route
@app.route("/")
def home():
    # Original Welcome Message
    # return "Hello, Flask!"

    # Updated Welcome Message to Test Automatic Reload
    return "Welcome to My First Flask Application!"

# About Route
@app.route("/about")
def about():
    return "My name is Bandar. I am a Software Engineering student."
