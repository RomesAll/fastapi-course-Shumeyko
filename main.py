from fastapi import FastAPI, HTTPException
import uvicorn

books = [
    {'id': 1, 'name': 'book1'},
    {'id': 2, 'name': 'book2'},
]

app = FastAPI()

@app.get('/books')
def get_books():
    return {'message': books}

@app.get('/books/{id}')
def get_book_by_id(id: int):
    for book in books:
        if book.get('id') == id:
            return {'message': book}
    raise HTTPException(status_code=400, detail='Not found')

@app.post('/books/append')
def append_book(name: str):
    books.append({'id': len(books) + 1, 'name': name})
    return {'message': 'ok'}

if __name__ == '__main__':
    uvicorn.run('main:app', reload=True)