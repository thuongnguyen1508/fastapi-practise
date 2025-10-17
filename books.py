from fastapi import FastAPI

app = FastAPI()

BOOKS = []

@app.get("/books/")
def read_books():
    return BOOKS
