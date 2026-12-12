-- Create Academy Database
CREATE DATABASE IF NOT EXISTS academy_db;

-- Select Academy Database
USE academy_db;

-- Create Courses Table
CREATE TABLE IF NOT EXISTS courses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    is_new BOOLEAN DEFAULT FALSE
);

-- Create Registrations Table
CREATE TABLE IF NOT EXISTS registrations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL,
    course_name VARCHAR(100) NOT NULL
);

-- Insert Academy Courses Without Duplicates
INSERT IGNORE INTO courses (name, description, price, is_new)
VALUES
('HTML Basics', 'Learn how to build web pages using HTML.', 300, FALSE),
('CSS Fundamentals', 'Learn how to style and design websites.', 400, FALSE),
('JavaScript', 'Learn how to make websites interactive.', 500, TRUE),
('Python Programming', 'Learn programming fundamentals using Python.', 600, FALSE),
('MySQL Database', 'Learn how to create and manage databases.', 450, FALSE),
('Git & GitHub', 'Learn version control and manage your projects.', 250, FALSE);
