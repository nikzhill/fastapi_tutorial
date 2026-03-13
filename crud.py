from fastapi import FastAPI, status
from pydantic import BaseModel
from fastapi.exceptions import HTTPException


books = [
    {"id": 1, "title": "The Alchemist", "author": "Paulo Coelho"},
    {"id": 2, "title": "To Kill a Mockingbird", "author": "Harper Lee"},
    {"id": 3, "title": "1984", "author": "George Orwell"},   
]

main = FastAPI()
@main.get("/books")
def get_books():
    return books

class Book(BaseModel):
    id: int
    title: str
    author: str


@main.post("/books")
def create_book(book: Book):
    new_book = book.model_dump()

    books.append(new_book)
    

@main.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")



class BookUpdate(BaseModel):
    id: int
    title: str
    author: str


@main.put("/books/{book_id}")
def update_book(book_id: int, book_update: BookUpdate):
    for book in books:
        if book["id"] == book_id:
            book["title"] = book_update.title
            book["author"] = book.update.author
            return book
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")        


@main.delete("/books/{book_id}")
def delete_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return {"message": "Book deleted successfully"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
 