from flask import Flask, jsonify, session, request
from flask_sqlalchemy import SQLAlchemy
from celery_app import celery, log_information
from celery.result import AsyncResult

app = Flask(__name__)
# DATABASE_URL = "sqlite:////home/yatish/learning/learn-python/Drf_app/db.sqlite3"

app.config["SQLALCHEMY_DATABASE_URI"] = ("sqlite:////home/yatish/learning/learn-python/Drf_app/db.sqlite3")

db = SQLAlchemy(app)

class Book(db.Model):
    __tablename__ = "Drf_book"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String)
    author = db.Column(db.String)
    description = db.Column(db.Text)
    price = db.Column(db.Integer)

@app.route("/book", methods = ["Post"])
def create_book():
    data = request.get_json()

    book = Book(title = data["title"], author = data["author"], description = data["description"], price = data["price"])
    db.session.add(book)
    db.session.commit()

    return jsonify({"message":"book created succesfullyyy", "id":book.id})

@app.route("/book", methods = ["Get"])
def get_book():
    book= Book.query.all()
    return jsonify([{"id":i.id, "title": i.title,"author":i.author, "decsription": i.description, "price": i.price}
                        for i in book
    ])

@app.route("/book/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    book = db.session.get(Book, book_id)

    if not book:
        return jsonify({"error": "Book not found"})

    data = request.get_json()

    book.title = data["title"]
    book.author = data["author"]
    book.description = data["description"]
    book.price = data["price"]

    db.session.commit()

    return jsonify({"message": "Book updated successfully"})

@app.route("/book/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    book = db.session.get(Book, book_id)

    if not book:
        return jsonify({"error": "Book not found"}), 404

    db.session.delete(book)
    db.session.commit()

    return jsonify({"message": "Book deleted successfully"})


@app.route("/notify/", methods=["POST"])
def user_info():

    data = request.get_json()
    msg = data["msg"]

    task = log_information.delay(msg)

    return jsonify({
        "message": "Task submitted successfully",
        "task_id": task.id,
        "status": "PENDING"
    }), 202


if __name__ == "__main__":
    app.run(debug=True, port=5000)

