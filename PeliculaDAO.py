from models import Pelicula
from sqlalchemy.orm import Session

class PeliculaDAO:
    def __init__(self, db_session: Session):
        self.db = db_session
    
    def crear(self, titulo, categoria_id, idioma_id):
        nueva_pelicula = Pelicula(
            titulo=titulo, 
            categoria_id=categoria_id, 
            idioma_id=idioma_id
        )
        self.db.add(nueva_pelicula)
        self.db.commit()
        self.db.refresh(nueva_pelicula)
        return nueva_pelicula
    
    def obtener_todos(self):
        return self.db.query(Pelicula).all()
    
    def actualizar(self, id_pelicula, titulo, categoria_id, idioma_id):
        pelicula = self.db.query(Pelicula).filter(Pelicula.id == id_pelicula).first()
        if pelicula:
            pelicula.titulo = titulo
            pelicula.categoria_id = categoria_id
            pelicula.idioma_id = idioma_id
            self.db.commit()
        return pelicula
    
    def eliminar(self, id_pelicula):
        pelicula = self.db.query(Pelicula).filter(Pelicula.id == id_pelicula).first()
        if pelicula:
            self.db.delete(pelicula)
            self.db.commit()
            return True
        return False
