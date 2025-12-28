from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
import pymysql

pymysql.install_as_MySQLdb()

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "mysql://root:@localhost/todoapp"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    task = db.Column(db.String(200), nullable=False)

# 👇 Create tables (Flask 3 compatible)
with app.app_context():
    db.create_all()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        task_text = request.form.get("task")

        if task_text and task_text.strip():
            todo = Todo(task=task_text.strip())
            db.session.add(todo)
            db.session.commit()

        return redirect("/")

    todos = Todo.query.all()
    return render_template("index.html", todos=todos)

@app.route("/delete/<int:id>")
def delete(id):
    todo = Todo.query.get(id)
    if todo:
        db.session.delete(todo)
        db.session.commit()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
