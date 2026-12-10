# Import Flask Components
from flask import Flask, request, jsonify

# Create a Flask Application
app = Flask(__name__)

# Store Tasks in Memory
tasks = [
    {
        "id": 1,
        "title": "Learn Flask",
        "description": "Study REST API concepts",
        "completed": False
    },
    {
        "id": 2,
        "title": "Learn Postman",
        "description": "Test REST API endpoints",
        "completed": False
    }
]



# GET - Retrieve All Tasks
@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify({"tasks": tasks}), 200

# GET - Retrieve a Specific Task by ID
@app.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):

    # Search for the Requested Task
    for task in tasks:
        if task["id"] == task_id:
            return jsonify({"task": task}), 200

    # Return an Error if the Task Does Not Exist
    return jsonify({"error": "Task not found"}), 404

# POST - Create a New Task
@app.route("/tasks", methods=["POST"])
def create_task():
    

    # Get Submitted JSON Data
    data = request.get_json()

    # Validate Required Fields
    if not isinstance(data, dict) or "title" not in data or "description" not in data:
        return jsonify({"error": "Title and description are required"}), 400

    # Validate Title
    if not isinstance(data["title"], str) or not data["title"].strip():
        return jsonify({"error": "Title must be a non-empty string"}), 400

    # Validate Description
    if not isinstance(data["description"], str) or not data["description"].strip():
        return jsonify({"error": "Description must be a non-empty string"}), 400

    # Validate Completed Status
    if "completed" in data and not isinstance(data["completed"], bool):
        return jsonify({"error": "Completed must be a boolean"}), 400

        # Generate a New Task ID
    new_id = max((task["id"] for task in tasks), default=0) + 1

    # Create a New Task
    new_task = {
        "id": new_id,
        "title": data["title"],
        "description": data["description"],
        "completed": data.get("completed", False)
    }

    # Add the New Task to the List
    tasks.append(new_task)


    # Return the Created Task
    return jsonify({"task": new_task}), 201

# PUT - Completely Update an Existing Task
@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):

    # Search for the Requested Task
    for task in tasks:
        if task["id"] == task_id:

            # Get Submitted JSON Data
            data = request.get_json()

            # Validate Required Fields
            if not isinstance(data, dict) or not all(
                field in data for field in ["title", "description", "completed"]
            ):
                return jsonify({"error": "All fields are required"}), 400

                        # Validate Title
            if not isinstance(data["title"], str) or not data["title"].strip():
                return jsonify({"error": "Title must be a non-empty string"}), 400

            # Validate Description
            if not isinstance(data["description"], str) or not data["description"].strip():
                return jsonify({"error": "Description must be a non-empty string"}), 400

             # Validate Completed Status
            if not isinstance(data["completed"], bool):
                return jsonify({"error": "Completed must be a boolean"}), 400
            
            # Update All Task Fields
            task["title"] = data["title"]
            task["description"] = data["description"]
            task["completed"] = data["completed"]

            # Return the Updated Task
            return jsonify({"task": task}), 200

    # Return an Error if the Task Does Not Exist
    return jsonify({"error": "Task not found"}), 404

# PATCH - Partially Update an Existing Task
@app.route("/tasks/<int:task_id>", methods=["PATCH"])
def partially_update_task(task_id):

    # Search for the Requested Task
    for task in tasks:
        if task["id"] == task_id:

            # Get Submitted JSON Data
            data = request.get_json()

            # Validate Submitted Data
            if not isinstance(data, dict) or not data:
                return jsonify({"error": "Update data is required"}), 400

                        # Validate Title
            if "title" in data and (not isinstance(data["title"], str) or not data["title"].strip()):
                return jsonify({"error": "Title must be a non-empty string"}), 400

            # Validate Description
            if "description" in data and (not isinstance(data["description"], str) or not data["description"].strip()):
                return jsonify({"error": "Description must be a non-empty string"}), 400

             # Validate Completed Status
            if "completed" in data and not isinstance(data["completed"], bool):
                return jsonify({"error": "Completed must be a boolean"}), 400
            
            # Update Only the Submitted Fields
            if "title" in data:
                task["title"] = data["title"]

            if "description" in data:
                task["description"] = data["description"]

            if "completed" in data:
                task["completed"] = data["completed"]

            # Return the Updated Task
            return jsonify({"task": task}), 200

    # Return an Error if the Task Does Not Exist
    return jsonify({"error": "Task not found"}), 404

# DELETE - Delete an Existing Task
@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):

    # Search for the Requested Task
    for task in tasks:
        if task["id"] == task_id:

            # Remove the Task from the List
            tasks.remove(task)

            # Return a Success Message
            return jsonify({"message": "Task deleted successfully"}), 200

    # Return an Error if the Task Does Not Exist
    return jsonify({"error": "Task not found"}), 404
