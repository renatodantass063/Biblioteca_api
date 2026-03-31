from fastapi import APIRouter, HTTPException
from schemas.livro import LivroCreate, LivroOut
from services.biblioteca_service import (
    criar_livro,
    listar_livros,
    buscar_livro
)

router = APIRouter(prefix="/livros", tags=["Livros"])


@router.post("", response_model=LivroOut)
def post_livro(data: LivroCreate):
    return criar_livro(data)


@router.get("", response_model=list[LivroOut])
def get_livros():
    return listar_livros()


@router.get("/{codigo}", response_model=LivroOut)
def get_livro(codigo: int):
    livro = buscar_livro(codigo)

    if not livro:
        raise HTTPException(status_code=404, detail="Livro não encontrado")

    return livro


@router.get("/{codigo}/preco-final")
def get_preco_final(codigo: int):
    livro = buscar_livro(codigo)

    if not livro:
        raise HTTPException(status_code=404, detail="Livro não encontrado")

    return {
        "id": livro.id,
        "titulo": livro.titulo,
        "preco_final": livro.preco_final()
    }