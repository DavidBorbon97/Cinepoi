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
    
    def actualizar (self, id_categoria, nombre):
        categoria = self.db.query(Categoria).filter(Categoria.id == id_categoria).first()
        if categoria:
            categoria.nombre = nombre
            self.db.commit()
        return categoria
    
    def eliminar (self, id_categoria):
        categoria = self.db.query(Categoria).filter(Categoria.id == id_categoria).first()
        if categoria:
            self.db.delete(categoria)
            self.db.commit()
            return True
        return False