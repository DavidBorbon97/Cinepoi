from models import Idioma
from sqlalchemy.orm import Session

class IdiomaDAO:
    def __init__(self, db_session: Session):
        self.db = db_session

    def crear(self, nombre):
        nuevo_idioma = Idioma(nombre=nombre)

        self.db.add(nuevo_idioma)
        self.db.commit()
        self.db.refresh(nuevo_idioma)

        return nuevo_idioma

    def obtener_todos(self):
        return self.db.query(Idioma).all()

    def actualizar (self, id_idioma, nombre):
        idioma = self.db.query(Idioma).filter(Idioma.id == id_idioma).first()
        if idioma:
            idioma.nombre = nombre
            self.db.commit()
        return idioma
    
    def eliminar (self, id_idioma):
        idioma = self.db.query(Idioma).filter(Idioma.id == id_idioma).first()
        if idioma:
            self.db.delete(idioma)
            self.db.commit()
            return True
        return False