from flask import Flask, request, jsonify

app = Flask(__name__)



books_list = [
    {"id": 0, "author": "Chinua Achebe", "language": "English", "title": "Things fall apart"},
    {"id": 1, "author": "Hans Christian Andersen", "language": "Danish", "title": "Fairy tales"},
    {"id": 2, "author": "Samuel Beckett", "language": "French, English", "title": "The trilogy"},
    {"id": 3, "author": "Giovanni Boccaccio", "language": "Italian", "title": "The Decameron"},
    {"id": 4, "author": "Jorge Luis Borges", "language": "Spanish", "title": "Ficciones"},
    {"id": 5, "author": "Emily Brontë", "language": "English", "title": "Wuthering Heights"},
]

@app.route('/books', methods=['GET', 'POST'])
def books():
    if request.method == 'GET':
        if books_list:
            return jsonify(books_list)
        return 'Nothing Found', 404

    if request.method == 'POST':
        data = request.form
        new_id = max(book['id'] for book in books_list) + 1

        new_book = {
            'id': new_id,
            'author': data['author'],
            'language': data['language'],
            'title': data['title']
        }

        books_list.append(new_book)
        return jsonify(new_book), 201


@app.route('/book/<int:id>', methods=['GET', 'PUT', 'DELETE'])
def single_book(id):

    book = next((b for b in books_list if b['id'] == id), None)

    if not book:
        return 'Book not found', 404

    if request.method == 'GET':
        return jsonify(book)

    if request.method == 'PUT':
        data = request.form
        book['author'] = data['author']
        book['language'] = data['language']
        book['title'] = data['title']
        return jsonify(book)

    if request.method == 'DELETE':
        books_list.remove(book)
        return jsonify({'message': 'Deleted successfully'})
    

if __name__ == '__main__':
    app.run(debug=True)
