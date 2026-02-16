from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:Wallstreet5@localhost/books_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    author = db.Column(db.String(100), primary_key=False)
    language = db.Column(db.String(100), primary_key=False)
    title = db.Column(db.String(200), primary_key=False)

    def to_dict(self):
        return {
            "id": self.id,
            "author": self.author,
            "language": self.language,
            "title": self.title
        }

with app.app_context():
    db.create_all()

@app.route('/books', methods=['GET', 'POST'])
def books():
    if request.method == 'GET':
        books = Book.query.all()
        return jsonify([book.to_dict() for book in books])

    if request.method == 'POST':
        data = request.form

        new_book = Book(
            author=data['author'],
            language=data['language'],
            title=data['title']
        )

        db.session.add(new_book)
        db.session.commit()

        return jsonify(new_book.to_dict()), 201


@app.route('/book/<int:id>', methods=['GET', 'PUT', 'DELETE'])
def single_book(id):

    book = Book.query.get(id)

    if not book:
        return jsonify({"error": "Book not found"}), 404

    if request.method == 'GET':
        return jsonify(book.to_dict())

    if request.method == 'PUT':
        data = request.form
        book.author = data['author']
        book.language = data['language']
        book.title = data['title']

        db.session.commit()
        return jsonify(book.to_dict())

    if request.method == 'DELETE':
        db.session.delete(book)
        db.session.commit()
        return jsonify({"message": "Deleted successfully"})


if __name__ == '__main__':
    app.run(debug=True)