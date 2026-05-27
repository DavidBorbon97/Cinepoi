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

@app.route("/categorias/<int:id_categoria>", methods=["PUT"])
def actualizar_categorias(id_categoria):
    data = request.get_json()
    session = get_session()
    dao = CategoriaDAO(session)
    try:
        actualizada = dao.actualizar(id_categoria, data["nombre"])
        if actualizada:
            return jsonify({"message": "CAtegoria actualizada con exito"}),200
        return jsonify({"error": "Categoria actualizada con exito"}),404
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}),500
    finally:
        session.close()

@app.route("/categorias/<int:id_categoria>", methods=["DELETE"])
def eliminar_categoria(id_categoria):
    session = get_session()
    dao = CategoriaDAO(session)
    try:
        exito = dao.eliminar(id_categoria)
        if exito:
            return jsonify({"message":"Categoria eliminada con exito"}), 200
        return jsonify({"message":"Caregoria eliminada con éxito"}),400
    except Exception as e:
            session.rollback()
            return jsonify({"message": "No se puede eliminar porque está asociada a una pelicula"}),400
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

@app.route("/idiomas/<int:id_idioma>", methods=["PUT"])
def actualizar_idioma(id_idioma):
    data = request.get_json()
    session = get_session()
    dao = IdiomaDAO(session)
    try:
        actualizado = dao.actualizar(id_idioma, data["nombre"])
        if actualizado:
            return jsonify({"message": "Idioma actualizado con éxito"}),200
        return jsonify({"error": "Idioma no encontrado"}),404
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}),500
    finally:
        session.close()

@app.route("/idiomas/<int:id_idioma>", methods=["DELETE"])
def eliminar_idioma(id_idioma):
    session = get_session()
    dao = IdiomaDAO(session)
    try:
        exito = dao.eliminar(id_idioma)
        if exito:
            return jsonify({"message": "Idioma eliminado con éxito"}), 200
        return jsonify({"error": "Idioma no encontrado"}),404
    except Exception as e:
        session.rollback()
        return jsonify({"error": "No se puede eliminar porque está asociado a una pelicula"}),400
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

@app.route("/clientes/<int:id_cliente>", methods=["PUT"])
def actualizar_cliente(id_cliente):
    data =request.get_json()
    session = get_session()
    dao = ClienteDAO(session)
    try:
        actualizado = dao.actualizar(id_cliente, data["nombre"], data["apellido"],data["correo"])
        if actualizado:
            return jsonify({"message":"Cliente actualizada con exito"}),200
        return jsonify({"error": "cliente no encontrado"}),404
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}),500
    finally:
        session.close()

@app.route("/cliente/<int:id_cliente>", methods=["DELETE"])
def eliminar_cliete(id_cliente):
    session= get_session()
    dao = ClienteDAO(session)
    try:
        exito = dao.eliminar(id_cliente)
        if exito:
            return jsonify({"message":"Cliente elimininado"}),200
        return jsonify({"error": "Clientre no encontrado"}),404
    except Exception as e:
        session.rollback()
        return jsonify({"error":"No se puede eliminar porque tiene alquileres activos"}),400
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
                "idioma_id": p.idioma_id,
                "categoria_nombre": p.categoria.nombre if p.categoria else "Sin Categorai",
                "idioma_nombre": p.idioma.nombre if p.idioma else "Sin Idioma"
            })
        return jsonify(resultado), 200
    finally:
        session.close()

@app.route("/peliculas/<int:id_pelicula>", methods=["PUT"])
def actualizar_pelicula(id_pelicula):
    data = request.get_json()
    session = get_session()
    dao = PeliculaDAO(session)
    try:
        actualizada =dao.actualizar(id_pelicula, data["titulo"], data["categoria_id"],data["idioma_id"])
        if actualizada:
            return jsonify({"message":"Pelicula actualizada con exito"}),200
        return jsonify({"error":"Pelicula no encontrada"}),404
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}),500
    finally:
        session.close()

@app.route("/peliculas/<int:id_pelicula>", methods=["DELETE"])
def eliminar_pelicula(id_pelicula):
    session = get_session()
    dao = PeliculaDAO(session)
    try:
        exito = dao.eliminar(id_pelicula)
        if exito:
            return jsonify({"message":"Pelicula personalizada eliminada con éxito"}),200
        return jsonify({"error":"Pelicula no encontrada"}),404
    except Exception as e:
        session.rollback()
        return jsonify({"error":"No se puede  eliminar porque está asociado a un alquiler actovo"}),400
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
                "fecha": a.fecha,
                "cliente_nombre": f"{a.cliente.nombre}{a.cliente.apellido}" if a.cliente else "Desconocido",
                "pelicula_titulo": a.pelicula.titulo if a.pelicula else "Sin Titulo"
            })
        return jsonify(resultado), 200
    finally:
        session.close()

@app.route("/alquileres/<int:id_alquiler>", methods=["PUT"])
def actualizar_alquiler(id_alquiler):
    data = request.get_json()
    session = get_session()
    dao = AlquilerDAO(session)
    try:
        actualizado = dao.actualizar(id_alquiler,data["cliente_id"], data["pelicula_id"], data["fecha"])
        if actualizado:
            return jsonify({"message":"Alquiler no enconstrado"}),200
        return jsonify({"error":"Alquiler no encontrado"}),404
    except Exception as e:
        session.rollback()
        return jsonify({"error":str(e)}),500
    finally:
        session.close()

@app.route("/alquileres/<int:id_alquiler>", methods=["DELETE"])
def eliminar_alquiler(id_alquiler):
    session=get_session()
    dao = AlquilerDAO(session)
    try:
        exito = dao.eliminar(id_alquiler)
        if exito:
            return jsonify({"error":"Alquiler eliminado con éxito"}),200
        return jsonify({"error":"Alquiler eliminado con éxito"}),404
    except Exception as e:
        session.rollback()
    finally:
        session.close()

if __name__ == "__main__":
    app.run(debug=True, port=5000)