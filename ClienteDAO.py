from models import Cliente  
from sqlalchemy.orm import Session

class ClienteDAO:
    def __init__(self, db_session: Session):
        self.db = db_session

    def crear(self,nombre, apellido, correo):
        nuevo_cliente = Cliente(nombre=nombre, apellido=apellido, correo=correo)
        self.db.add(nuevo_cliente)
        self.db.commit()
        self.db.refresh(nuevo_cliente)
        return nuevo_cliente
    
    def obtener_todos(self):
        return self.db.query(Cliente).all()
    
    def actualizar(self, id_cliente, nombre, apellido, correo):
        cliente = self.db.query(Cliente).filter(Cliente.id == id_cliente).first()
        if cliente:
            cliente.nombre = nombre
            cliente.apellido = apellido
            cliente.correo = correo
            self.db.commit()
        return cliente
    
    def eliminar(self, id_cliente):
        cliente = self.db.query(Cliente).filter(Cliente.id == id_cliente).first()
        if cliente:
            self.db.delete(cliente)
            self.db.commit()
            return True
        return False