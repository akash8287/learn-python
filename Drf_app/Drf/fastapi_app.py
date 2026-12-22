from fastapi import FastAPI,  Depends, Body
from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from typing import Annotated

# Database setup
DATABASE_URL = "sqlite:////home/yatish/learning/learn-python/Drf_app/db.sqlite3"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Book(Base):
    __tablename__ = "Drf_book"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    author = Column(String)
    description = Column(String)
    price = Column(Integer)
 
app = FastAPI(title = "Django + fastapi + flask")

def get_db():
    db = SessionLocal()
    try: 
        yield db
    finally:
        db.close()

@app.get("/book")
def get_books(db: Session = Depends(get_db)):
    return db.query(Book).all()

@app.post("/book")
def create_book(title: Annotated[str, Body()],author: Annotated[str, Body()],description: Annotated[str, Body()],price: Annotated[int, Body()],db: Session = Depends(get_db)):
    book = Book(title=title,author=author,description=description,price=price)

    db.add(book)
    db.commit()
    db.refresh(book)

    return book

@app.put("/book/{book_id}")
def update_book(book_id: int,title: Annotated[str, Body()],author: Annotated[str, Body()],description: Annotated[str, Body()],price: Annotated[int, Body()],db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == book_id).first()

    if not book:
        return {"error": "Book not found"}

    book.title = title
    book.author = author
    book.description = description
    book.price = price

    db.commit()
    db.refresh(book)

    return book

@app.delete("/book/{book_id}")
def delete_book(book_id:int, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == book_id).first()

    if not book:
        return {"error":"Book not founddddd"}

    db.delete(book)
    db.commit()

    return {"messaage": "Book deleted successfullyyyyyy"}