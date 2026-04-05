from flask import Flask, request, jsonify

app = Flask(__name__)

# Sample database
tasks = [
    {"id": 1, "title": "Write API code", "done": False},
    {"id": 2, "title": "Review PR", "done": True}
]

# GET all tasks
@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)

# GET task by ID
@app.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    task = next((t for t in tasks if t["id"] == task_id), None)
    return jsonify(task) if task else ("Task not found", 404)

# POST a new task
@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.get_json()
    new_task = {
        "id": tasks[-1]["id"] + 1 if tasks else 1,
        "title": data["title"],
        "done": False
    }
    tasks.append(new_task)
    return jsonify(new_task), 201

# PUT update task
@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    data = request.get_json()
    for task in tasks:
        if task["id"] == task_id:
            task.update(data)
            return jsonify(task)
    return ("Task not found", 404)

# DELETE task
@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    return ("Deleted", 204)

if __name__ == "__main__":
    app.run(debug=True)
