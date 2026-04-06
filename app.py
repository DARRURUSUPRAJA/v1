from flask import Flask, request

app = Flask(__name__)

tasks = []

@app.route('/')
def home():
    return "Task Manager v1 Running"

@app.route('/add/<task>')
def add(task):
    tasks.append({"task": task, "status": "Pending"})
    return f"Task '{task}' added"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)