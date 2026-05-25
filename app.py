from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from models import SessionLocal
from CategoriaDAO import CategoriaDAO
from IdiomaDAO import IdiomaDAO
from ClienteDAO import ClienteDAO
from PeliculaDAO import PeliculaDAO
from AlquilerDAO import AlquilerDAO

app = Flask(__name__)
CORS(app)

def get_session():
    return SessionLocal()

@app.route('/')
def index():
    return render_template('index.html')

# --- CATEGORÍAS ---

@app.route("/categorias", methods=["POST"])
def crear_categoria():
    data = request.get_json()

    if "nombre" not in data or not data["nombre"].strip():
        return jsonify({"error": "El campo 'nombre' es obligatorio"}), 400
    
    session = get_session()
    dao = CategoriaDAO(session)
    try:
        nueva = dao.crear(nombre=data["nombre"])
        return jsonify({"message": "Categoría creada con éxito", "id": nueva.id}), 201
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

@app.route("/categorias", methods=["GET"])
def listar_categorias():
    session = get_session()
    dao = CategoriaDAO(session)
    try:
        categorias = dao.obtener_todos()
        resultado = [{"id": c.id, "nombre": c.nombre} for c in categorias]
        return jsonify(resultado), 200
    finally:
        session.close()

# --- IDIOMAS ---

@app.route("/idiomas", methods=["POST"])
def crear_idioma():
    data = request.get_json()
    
    if "nombre" not in data or not data["nombre"].strip():
        return jsonify({"error": "El campo 'nombre' es obligatorio"}), 400
    
    session = get_session()
    dao = IdiomaDAO(session)
    try:
        nuevo = dao.crear(nombre=data["nombre"])
        return jsonify({"message": "Idioma creado con éxito", "id": nuevo.id, "nombre": nuevo.nombre}), 201
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

@app.route("/idiomas", methods=["GET"])
def listar_idiomas():
    session = get_session()
    dao = IdiomaDAO(session)
    try:
        idiomas = dao.obtener_todos()
        resultado = [{"id": i.id, "nombre": i.nombre} for i in idiomas]
        return jsonify(resultado), 200
    finally:
        session.close()

# --- CLIENTES ---

@app.route('/clientes', methods=['POST'])
def crear_cliente():
    session = SessionLocal()
    try:
        data = request.get_json()
        cliente_dao = ClienteDAO(session)
        nuevo = cliente_dao.crear(
            nombre=data['nombre'],
            apellido=data['apellido'],
            correo=data['correo']
        )
        return jsonify({"message": "Cliente creado con éxito", "id": nuevo.id}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400
    finally:
        session.close()

@app.route('/clientes', methods=['GET'])
def listar_clientes():
    session = SessionLocal()
    try:
        cliente_dao = ClienteDAO(session)
        lista = cliente_dao.obtener_todos()
        resultado = []
        for c in lista:
            resultado.append({
                "id": c.id,
                "nombre": c.nombre,
                "apellido": c.apellido,
                "correo": c.correo
            })
        return jsonify(resultado), 200
    finally:
        session.close()

# --- PELÍCULAS ---

@app.route("/peliculas", methods=['POST'])
def crear_pelicula():
    session = SessionLocal()
    try:
        data = request.get_json()
        pelicula_dao = PeliculaDAO(session)
        nueva = pelicula_dao.crear(
            titulo=data['titulo'],
            categoria_id=data['categoria_id'],
            idioma_id=data['idioma_id']
        )
        return jsonify({"message": "Película creada con éxito", "id": nueva.id}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400
    finally:
        session.close()

@app.route('/peliculas', methods=['GET'])
def listar_peliculas():
    session = SessionLocal()
    try:
        pelicula_dao = PeliculaDAO(session)
        lista = pelicula_dao.obtener_todos()
        resultado = []
        for p in lista:
            resultado.append({
                "id": p.id,
                "titulo": p.titulo,
                "categoria_id": p.categoria_id,
                "idioma_id": p.idioma_id
            })
        return jsonify(resultado), 200
    finally:
        session.close()

# --- ALQUILERES ---

@app.route('/alquileres', methods=['POST'])
def crear_alquiler():
    session = SessionLocal()
    try: 
        data = request.get_json()
        alquiler_dao = AlquilerDAO(session)
        nuevo = alquiler_dao.crear(
            cliente_id=data['cliente_id'],
            pelicula_id=data['pelicula_id'],
            fecha=data['fecha']
        )
        return jsonify({"message": "Alquiler registrado con éxito", "id": nuevo.id}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400
    finally:
        session.close()

@app.route('/alquileres', methods=['GET'])
def listar_alquileres():
    session = SessionLocal()
    try:
        alquiler_dao = AlquilerDAO(session)
        lista = alquiler_dao.obtener_todos()
        resultado = []
        for a in lista:
            resultado.append({
                "id": a.id,
                "cliente_id": a.cliente_id,
                "pelicula_id": a.pelicula_id,
                "fecha": a.fecha
            })
        return jsonify(resultado), 200
    finally:
        session.close()

if __name__ == "__main__":
    app.run(debug=True, port=5000)