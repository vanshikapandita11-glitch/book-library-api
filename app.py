from flask import Flask, request, jsonify
from database import execute_query, fetch_query

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({"message": "Welcome to Book Library API"})

@app.route('/api/books', methods=['POST'])
def create_book():
    try:
        data = request.get_json()
        if not data.get('title') or not data.get('author'):
            return jsonify({"error": "Title and author are required"}), 400
        
        query = "INSERT INTO books (title, author, isbn, publication_year, genre, pages, available_copies) VALUES (%s, %s, %s, %s, %s, %s, %s)"
        params = (data.get('title'), data.get('author'), data.get('isbn'), data.get('publication_year'), data.get('genre'), data.get('pages'), data.get('available_copies', 1))
        
        book_id = execute_query(query, params)
        return jsonify({"message": "Book created successfully", "id": book_id}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/books', methods=['GET'])
def get_all_books():
    try:
        query = "SELECT * FROM books"
        books = fetch_query(query)
        return jsonify(books), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    try:
        query = "SELECT * FROM books WHERE id = %s"
        books = fetch_query(query, (book_id,))
        if not books:
            return jsonify({"error": "Book not found"}), 404
        return jsonify(books[0]), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    try:
        data = request.get_json()
        query = "UPDATE books SET title = %s, author = %s, isbn = %s, publication_year = %s, genre = %s, pages = %s, available_copies = %s WHERE id = %s"
        params = (data.get('title'), data.get('author'), data.get('isbn'), data.get('publication_year'), data.get('genre'), data.get('pages'), data.get('available_copies'), book_id)
        execute_query(query, params)
        return jsonify({"message": "Book updated successfully"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    try:
        query = "DELETE FROM books WHERE id = %s"
        execute_query(query, (book_id,))
        return jsonify({"message": "Book deleted successfully"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/books/search', methods=['GET'])
def search_books():
    try:
        author = request.args.get('author')
        title = request.args.get('title')
        genre = request.args.get('genre')
        if author:
            query = "SELECT * FROM books WHERE author LIKE %s"
            books = fetch_query(query, (f'%{author}%',))
        elif title:
            query = "SELECT * FROM books WHERE title LIKE %s"
            books = fetch_query(query, (f'%{title}%',))
        elif genre:
            query = "SELECT * FROM books WHERE genre LIKE %s"
            books = fetch_query(query, (f'%{genre}%',))
        else:
            return jsonify({"error": "Please provide author, title, or genre parameter"}), 400
        return jsonify(books), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=8080)
