from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# static 폴더 연결
app.mount("/static", StaticFiles(directory="static"), name="static")

books = [
    {"id": 1, "title": "파이썬 입문", "author": "김철수", "year": 2021},
    {"id": 2, "title": "FastAPI 실전", "author": "이영희", "year": 2023},
    {"id": 3, "title": "파이썬 웹개발", "author": "김철수", "year": 2022},
    {"id": 4, "title": "데이터 분석 기초", "author": "박민수", "year": 2020},
    {"id": 5, "title": "FastAPI로 배우는 백엔드", "author": "이영희", "year": 2024},
]

@app.get("/")
def read_root():
    return {"message": "Hello World!!!"}

# 1. 전체 목록 조회
@app.get("/books")
def list_books():
    return books

# 2. ⭐ [중요] 검색 엔드포인트를 {book_id} 보다 위에 작성해야 합니다!
@app.get("/books/search")
def search_books(keyword: str = ""):
    results = [b for b in books if keyword.lower() in b["title"].lower()]
    return results

# 3. 단건 조회 (검색 엔드포인트보다 아래에 위치)
@app.get("/books/{book_id}")
def read_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")

@app.get("/info")
def info():
    return {"name": "도서관리 API", "version": "0.1.0"}


