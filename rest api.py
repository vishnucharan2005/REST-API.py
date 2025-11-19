from flask import Flask, request, jsonify, abort
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///task.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)  
    title = db.Column(db.String(200), nullable=False)
    done = db.Column(db.Boolean, default=False)
    def to_dict(self):
        return {
            "id": self.id,"title": self.title, "done": self.done
        }
def create_tables():
    db.create_all() 
def list_tasks():
    tasks = Task.query.all()
    return jsonify([task.to_dict() for task in tasks])    
def get_task(task_id):
    task = Task.query.get_or_404(task_id) 
    return jsonify(task.to_dict())       
def create_task():
    data = request.get_json(force=True)
    if not data.get("title"):
        abort(400, "title is required")
    task = Task(title=data["title"])
    db.session.add(task)
    db.session.commit()
    return jsonify(task.to_dict()), 201
def update_task(task_id):
    data= request.get_json(force=True)
    task= Task.query.get_or_404(task_id)
    if "title" in data:
        task.title = data["title"]
    if "done" in data:
        task.done = bool(data["done"])
    db.session.commit()    
    return jsonify(task.to_dict())
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    return "", 204
if __name__ == "__main__":
    app.run(debug=True)
