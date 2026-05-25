from models import Alquiler
from sqlalchemy.orm import Session

class AlquilerDAO:
    def __init__(self, db_session: Session):
        self.db = db_session

    def crear(self, cliente_id, pelicula_id, fecha):
        nuevo_alquiler = Alquiler(cliente_id = cliente_id, pelicula_id = pelicula_id, fecha = fecha)
        self.db.add(nuevo_alquiler)
        self.db.commit()
        self.db.refresh(nuevo_alquiler)
        return nuevo_alquiler
    
    def obtener_todos(self):
        return self.db.query(Alquiler).all()
    
    def actualizar(self, id_alquiler, cliente_id, pelicula_id, fecha):
        alquiler = self.db.query(Alquiler).filter(Alquiler.id == id_alquiler).first()
        if alquiler:
            alquiler.cliente_id = cliente_id
            alquiler.pelicula_id = pelicula_id
            alquiler.fecha = fecha
            self.db.commit()
        return alquiler
    
    def eliminar(self, id_alquiler):
            alquiler = self.db.query(Alquiler).filter(Alquiler.id == id_alquiler).first()
            if alquiler:
                self.db.delete(alquiler)
                self.db.commit()
                return True
            return False