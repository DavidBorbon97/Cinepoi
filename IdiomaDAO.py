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

