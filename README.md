# Book Library Management REST API

A RESTful API built with Flask and MySQL for managing a book library system. Supports full CRUD operations, search functionality, and proper error handling.

## Features

- Create, Read, Update, and Delete books
- Search books by title, author, or genre
- Input validation and error handling
- RESTful API design with proper HTTP methods
- MySQL database integration
- JSON request/response format

## Technologies Used

- **Python 3.10**
- **Flask** - Web framework
- **MySQL** - Database
- **mysql-connector-python** - Database driver

## Database Schema

**Table: books**
- `id` (INT, PRIMARY KEY, AUTO_INCREMENT)
- `title` (VARCHAR(200), NOT NULL)
- `author` (VARCHAR(100), NOT NULL)
- `isbn` (VARCHAR(13), UNIQUE)
- `publication_year` (INT)
- `genre` (VARCHAR(50))
- `pages` (INT)
- `available_copies` (INT, DEFAULT 1)
- `created_at` (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP)

## Installation & Setup

### Prerequisites
- Python 3.x
- MySQL

### Steps

1. Clone the repository
```bash
git clone <your-repo-url>
cd book-library-api
```

2. Install dependencies
```bash
pip3 install -r requirements.txt
```

3. Set up MySQL database
```sql
CREATE DATABASE book_library;
USE book_library;

CREATE TABLE books (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(200) NOT NULL,
    author VARCHAR(100) NOT NULL,
    isbn VARCHAR(13) UNIQUE,
    publication_year INT,
    genre VARCHAR(50),
    pages INT,
    available_copies INT DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

4. Configure database connection in `config.py`
```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'your_password',
    'database': 'book_library'
}
```

5. Run the application
```bash
python3 app.py
```

The API will be available at `http://localhost:8080`

## API Endpoints

### 1. Get All Books
```
GET /api/books
```
Returns a list of all books in the library.

**Response:**
```json
[
  {
    "id": 1,
    "title": "Harry Potter",
    "author": "J.K. Rowling",
    "isbn": "9780439708180",
    "publication_year": 1997,
    "genre": "Fantasy",
    "pages": 309,
    "available_copies": 3,
    "created_at": "2026-01-03 10:30:00"
  }
]
```

### 2. Get Single Book
```
GET /api/books/<id>
```
Returns details of a specific book by ID.

### 3. Create a Book
```
POST /api/books
Content-Type: application/json
```

**Request Body:**
```json
{
  "title": "1984",
  "author": "George Orwell",
  "isbn": "9780451524935",
  "publication_year": 1949,
  "genre": "Dystopian",
  "pages": 328,
  "available_copies": 2
}
```

**Response:**
```json
{
  "message": "Book created successfully",
  "id": 2
}
```

### 4. Update a Book
```
PUT /api/books/<id>
Content-Type: application/json
```

**Request Body:** Same as Create Book

### 5. Delete a Book
```
DELETE /api/books/<id>
```

**Response:**
```json
{
  "message": "Book deleted successfully"
}
```

### 6. Search Books
```
GET /api/books/search?author=<name>
GET /api/books/search?title=<title>
GET /api/books/search?genre=<genre>
```

Search by author, title, or genre (partial matches supported).

**Example:**
```
GET /api/books/search?author=Rowling
```

## Example Usage

### Using cURL

**Add a book:**
```bash
curl -X POST http://localhost:8080/api/books \
  -H "Content-Type: application/json" \
  -d '{"title":"The Great Gatsby","author":"F. Scott Fitzgerald","isbn":"9780743273565","publication_year":1925,"genre":"Classic","pages":180,"available_copies":4}'
```

**Get all books:**
```bash
curl http://localhost:8080/api/books
```

**Search by author:**
```bash
curl "http://localhost:8080/api/books/search?author=Fitzgerald"
```

## Project Structure
```
book-library-api/
│
├── app.py              # Main Flask application with API routes
├── database.py         # Database connection and helper functions
├── config.py           # Database configuration
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

## Error Handling

The API returns appropriate HTTP status codes:
- `200` - Success
- `201` - Created
- `400` - Bad Request (validation error)
- `404` - Not Found
- `500` - Internal Server Error

## Future Enhancements

- Add user authentication
- Implement pagination for large datasets
- Add book borrowing/return functionality
- Include book cover image upload
- Add filtering by multiple criteria

## Author

Vanshika Pandita  
[LinkedIn](https://www.linkedin.com/in/vanshika-pandita-a58b78255)

## License

This project is open source and available for educational purposes.
