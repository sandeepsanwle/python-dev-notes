# ⚡ FastAPI Cheat Sheet

## Install & Run
```bash
pip install "fastapi[standard]" uvicorn
uvicorn main:app --reload
# Docs at http://localhost:8000/docs
```

## Minimal App
```python
from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello"}
```

## Parameters
```python
@app.get("/items/{item_id}")
def read(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
```

## Pydantic Models
```python
from pydantic import BaseModel, Field

class Item(BaseModel):
    name: str
    price: float = Field(gt=0)
    in_stock: bool = True

@app.post("/items/")
def create(item: Item):
    return item
```

## Dependencies
```python
from fastapi import Depends

def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()

@app.get("/users/")
def users(db = Depends(get_db)):
    return db.query(User).all()
```

## Status, Errors, Response Model
```python
from fastapi import HTTPException, status

@app.get("/items/{id}", response_model=Item, status_code=200)
def get_item(id: int):
    if id not in db:
        raise HTTPException(status_code=404, detail="Not found")
    return db[id]
```

## Auth (JWT bearer) Skeleton
```python
from fastapi.security import OAuth2PasswordBearer
oauth2 = OAuth2PasswordBearer(tokenUrl="token")

@app.get("/me")
def me(token: str = Depends(oauth2)):
    return decode(token)
```

## Background Tasks & Middleware
```python
from fastapi import BackgroundTasks

@app.post("/send")
def send(bg: BackgroundTasks):
    bg.add_task(send_email, "to@x.com")
    return {"queued": True}

@app.middleware("http")
async def add_timing(request, call_next):
    response = await call_next(request)
    return response
```

---

[⬅️ Back to Cheat Sheets](./README.md)
