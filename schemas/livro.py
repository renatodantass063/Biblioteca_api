from pydantic import BaseModel

class LivroCreate(BaseModel):
    titulo: str
    autor: str
    preco: float

class LivroOut(BaseModel):
    id: int
    titulo: str
    autor: str
    preco: float