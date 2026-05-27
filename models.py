from sqlalchemy import ForeignKey, create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

Base = declarative_base()

connection_string = "mysql+mysqlconnector://root:1234@localhost:3306/pelicula_db"
engine = create_engine(connection_string, echo=True)
SessionLocal = sessionmaker(bind=engine)

class Categoria(Base):
    __tablename__ = 'categoria'
    id = Column(Integer, primary_key=True)
    nombre = Column(String(100), nullable=False)

class Idioma(Base):
    __tablename__ ='idioma'
    id = Column(Integer, primary_key=True)
    nombre = Column(String(100), nullable=False)

class Cliente(Base):
    __tablename__ = "cliente"
    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100),nullable=False)
    apellido = Column(String(100), nullable=False)
    correo = Column(String(100),nullable=False, unique=True)

class Pelicula(Base):
    __tablename__ = "pelicula"
    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String(150), nullable=False)
    categoria_id =Column(Integer, ForeignKey("categoria.id"), nullable=False)
    idioma_id = Column(Integer, ForeignKey("idioma.id"), nullable=False)

    categoria = relationship("Categoria")
    idioma = relationship("Idioma")

class Alquiler(Base):
    __tablename__ = "alquiler"
    id = Column(Integer, primary_key=True, autoincrement=True)
    cliente_id = Column(Integer, ForeignKey("cliente.id"),nullable=False)
    pelicula_id = Column(Integer, ForeignKey("pelicula.id"),nullable=False)
    fecha = Column(String(50), nullable=False)

    cliente = relationship("Cliente")
    pelicula = relationship("Pelicula")

if __name__ == "__main__":
    print("Conectando a la base de datos y creando tablas...")
    Base.metadata.create_all(engine)
    print("¡Tablas creadas exitosamente!")