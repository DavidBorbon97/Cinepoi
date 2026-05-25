from models import Categoria
from sqlalchemy.orm import Session

class CategoriaDAO:
    def __init__(self, db_session: Session):
        self.db = db_session

    def crear(self, nombre):
        nueva_categoria = Categoria(nombre=nombre)
        self.db.add(nueva_categoria)
        self.db.commit()
        self.db.refresh(nueva_categoria)
        return nueva_categoria

    def obtener_todos(self):
        return self.db.query(Categoria).all()
    