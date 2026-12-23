from fastapi import FastAPI
import json
import os

app = FastAPI(title="Library Management API")
FILE = "books.json"

# Create file if not exists
if not os.path.exists(FILE):
    with open(FILE, "w") as f:
        json.dump([], f)

def load_data():
    with open(FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)

@app.get("/books")
def get_books():
    return load_data()

@app.post("/add-book")
def add_book(title: str, author: str, category: str):
    data = load_data()
    new_id = max([b["id"] for b in data], default=0) + 1
    data.append({"id": new_id, "title": title, "author": author, "category": category, "status": "Available", "issued_to": ""})
    save_data(data)
    return {"message": "Book Added Successfully"}

@app.post("/issue-book/{book_id}")
def issue_book(book_id: int, student: str):
    data = load_data()
    for b in data:
        if b["id"] == book_id:
            b["status"] = "Issued"
            b["issued_to"] = student
    save_data(data)
    return {"message": "Book Issued Successfully"}

@app.post("/return-book/{book_id}")
def return_book(book_id: int):
    data = load_data()
    for b in data:
        if b["id"] == book_id:
            b["status"] = "Available"
            b["issued_to"] = ""
    save_data(data)
    return {"message": "Book Returned Successfully"}

@app.delete("/delete-book/{book_id}")
def delete_book(book_id: int):
    data = load_data()
    data = [b for b in data if b["id"] != book_id]
    save_data(data)
    return {"message": "Book Deleted Successfully"}