from dataclasses import dataclass

@dataclass
class Livro:
    id: int
    titulo: str
    autor: str
    preco: float

    def preco_final(self):
        return self.preco * 1.1