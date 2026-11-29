// Get the Button and Heading
const button = document.getElementById("colorBtn");
const title = document.getElementById("title");

// Change Heading Color on Click
button.addEventListener("click", function (e) {
    if (title.style.color === "red") {
        title.style.color = "blue";
    } else {
        title.style.color = "red";
    }

    console.log(e.target);
});

// Get the Name Input and Preview
const nameInput = document.getElementById("nameInput");
const preview = document.getElementById("preview");

// Display the Name While Typing
nameInput.addEventListener("input", function () {
    preview.textContent = nameInput.value;
});

// Detect Keyboard Events
document.addEventListener("keydown", function (e) {
    console.log("Key pressed!");
    console.log(e);
    console.log(e.key);
});


// Get the Form, Email Input and Message
const form = document.getElementById("myForm");
const emailInput = document.getElementById("emailInput");
const message = document.getElementById("message");


// Handle Form Submission
form.addEventListener("submit", function (e) {
    e.preventDefault();

    if (emailInput.value === "") {
        message.textContent = "Please enter your email";
    } else {
        message.textContent = "Thank you! We will contact you at " + emailInput.value;
    }
});
