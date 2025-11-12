GET_BOOKS_BY_GENRE = "SELECT * FROM books WHERE genre = ?"

COUNT_BOOKS_BY_GENRE = "SELECT genre, COUNT(*) FROM books GROUP BY genre"

AUTHORS_WITH_MORE_THAN_3_BOOKS = """
SELECT a.name, COUNT(b.id) as books_count
FROM authors a
JOIN books b ON a.id = b.author_id
GROUP BY a.id
HAVING books_count > 3
"""

CREATE_BORROWED_VIEW = """
CREATE VIEW IF NOT EXISTS borrowed_books AS
SELECT b.title, a.name as author_name, r.name as reader_name
FROM books b
JOIN authors a ON b.author_id = a.id
JOIN borrowings bo ON bo.book_id = b.id
JOIN readers r ON bo.reader_id = r.id
WHERE b.is_borrowed = 1
"""
