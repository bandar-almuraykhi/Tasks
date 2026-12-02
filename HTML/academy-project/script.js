// Variables and Data Types
const academyName = "Code Academy";
const pricePerHour = 50;
let isOpen = true;
let discount;
let selectedCourse = null;

// Print Variables and Their Types
console.log(academyName, typeof academyName);
console.log(pricePerHour, typeof pricePerHour);
console.log(isOpen, typeof isOpen);
console.log(discount, typeof discount);
console.log(selectedCourse, typeof selectedCourse);

// Calculate Total Price
function calculatePrice(hours, price) {
    return hours * price;
}

// Calculate Discount
function getDiscount(hours) {
    if (hours >= 20) {
        return 0.20;
    } else if (hours >= 10) {
        return 0.10;
    } else {
        return 0;
    }
}

// Get Level Message
function getLevelMessage(level) {
    switch (level) {
        case "beginner":
            return "Welcome, Beginner!";
        case "intermediate":
            return "Welcome, Intermediate!";
        case "advanced":
            return "Welcome, Advanced!";
        default:
            return "Invalid Level";
    }
}

// Test Functions
// console.log(calculatePrice(10, pricePerHour));
// console.log(getDiscount(20));
// console.log(getLevelMessage("beginner"));

// Display Academy Registration Status
const footerInfo = document.getElementById("footerInfo");

if (isOpen) {
    footerInfo.innerHTML =
        "<strong>" + academyName + "</strong> is open for registration.";
} else {
    footerInfo.innerHTML =
        "<strong>" + academyName + "</strong> is closed for registration.";
}

// Update Main Heading
const title = document.getElementById("title");

title.textContent = "Welcome to " + academyName;

// Count Course Cards
const cards = document.getElementsByClassName("card");

console.log("Number of courses:", cards.length);

// Change Course Prices Color
const prices = document.querySelectorAll(".price");

for (let i = 0; i < prices.length; i++) {
    prices[i].style.color = "green";
}

// Number Course Headings
const headings = document.getElementsByTagName("h3");

for (let i = 0; i < headings.length; i++) {
    headings[i].textContent = (i + 1) + ". " + headings[i].textContent;
}

// Highlight the Most Popular Course
const firstCard = document.querySelector(".card");

firstCard.querySelector("h3").style.color = "blue";

// Calculate Prices Within Budget
const budget = 1000;

for (let hours = 1; hours <= 30; hours++) {

    if (hours % 2 !== 0) {
        continue;
    }

    let totalPrice = calculatePrice(hours, pricePerHour);

    if (totalPrice > budget) {
        break;
    }

    console.log(hours + " hours = " + totalPrice + " SAR");
}

// Display Remaining Seats
let seats = 5;

while (seats > 0) {

    if (seats === 1) {
        console.log(seats + " seat left");
    } else {
        console.log(seats + " seats left");
    }

    seats--;
}

// Display Welcome Message
let count = 1;

// Do while executes at least once before checking the condition
do {
    console.log("Welcome to " + academyName);
    count++;
} while (count < 1);

// Logical and Comparison Operators
let hours = 10;

console.log(isOpen && pricePerHour < 100);
console.log(hours >= 10 || isOpen);
console.log(!isOpen);
console.log(5 === "5");

// Get All Course Selection Buttons
const chooseButtons = document.querySelectorAll(".choose-btn");

// Handle Course Selection
for (let i = 0; i < chooseButtons.length; i++) {

    chooseButtons[i].addEventListener("click", function (e) {

        if (e.target.textContent === "Selected ✓") {

            e.target.textContent = "Choose";
            e.target.style.backgroundColor = "";
            e.target.style.color = "";

        } else {

            e.target.textContent = "Selected ✓";
            e.target.style.backgroundColor = "green";
            e.target.style.color = "white";

        }

        console.log(e.target);

    });

}

// Get Calculator Elements
const hoursInput = document.getElementById("hoursInput");
const calcBtn = document.getElementById("calcBtn");
const priceResult = document.getElementById("priceResult");

// Handle Price Calculation
calcBtn.addEventListener("click", function () {

    if (hoursInput.value === "") {
        priceResult.innerHTML = "Please enter the number of hours.";
    } else {

        let hours = Number(hoursInput.value);

        let totalPrice = calculatePrice(hours, pricePerHour);

        discount = getDiscount(hours);

        let finalPrice = totalPrice - (totalPrice * discount);

        priceResult.innerHTML =
            "Total Price: " + totalPrice + " SAR<br>" +
            "Discount: " + (discount * 100) + "%<br>" +
            "Final Price: <strong>" + finalPrice + " SAR</strong>";
    }

});

// Get Name Input and Preview
const nameInput = document.getElementById("nameInput");
const preview = document.getElementById("preview");

// Display Name While Typing
nameInput.addEventListener("input", function () {

    preview.textContent = "Hello, " + nameInput.value + "!";

});

// Detect Keyboard Events in Hours Input
hoursInput.addEventListener("keydown", function () {

    console.log("Typing...");

});

// Get Registration Form Elements
const registerForm = document.getElementById("registerForm");
const emailInput = document.getElementById("emailInput");
const courseSelect = document.getElementById("courseSelect");
const formMessage = document.getElementById("formMessage");

// Handle Registration Form Submission
registerForm.addEventListener("submit", function (e) {

    e.preventDefault();

    if (nameInput.value.trim() === "" || emailInput.value.trim() === "") {

        formMessage.textContent = "Please enter your name and email.";
        formMessage.style.color = "red";

    } else {

        selectedCourse = courseSelect.value;

        formMessage.textContent =
            "Thank you, " + nameInput.value +
            "! You have registered for " + selectedCourse + ".";

        formMessage.style.color = "green";

    }

});

// Handle Invalid Form Fields
registerForm.addEventListener("invalid", function () {

    formMessage.textContent = "Please enter a valid name and email.";
    formMessage.style.color = "red";

}, true);
