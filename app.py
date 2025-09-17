from flask import Flask, jsonify, request

app = Flask(__name__)

# Lista inicial de productos
productos = [
    {"id": 1, "nombre": "Laptop", "precio": 5500},
    {"id": 2, "nombre": "Mouse", "precio": 150},
    {"id": 3, "nombre": "Teclado", "precio": 250}
]

# Ruta de bienvenida
@app.route('/')
def inicio():
    return 'Bienvenido al sistema de productos.'

# Ruta /acerca
@app.route('/acerca')
def acerca():
    return jsonify({
        "aplicacion": "Gestion de Productos",
        "version": 1.0,
        "autor": "Vladimir Huanca Choque"
    })

# GET /productos → todos los productos
@app.route('/productos', methods=['GET'])
def obtener_productos():
    return jsonify(productos)

# GET /productos/<id> → producto por ID
@app.route('/productos/<int:id>', methods=['GET'])
def obtener_producto(id):
    producto = next((p for p in productos if p["id"] == id), None)
    if producto:
        return jsonify(producto)
    return jsonify({"error": "Producto no encontrado"}), 404

# POST /productos → insertar nuevo producto
@app.route('/productos', methods=['POST'])
def agregar_producto():
    nuevo = request.get_json()
    if not nuevo or "nombre" not in nuevo or "precio" not in nuevo:
        return jsonify({"error": "Datos incompletos"}), 400
    nuevo_id = max(p["id"] for p in productos) + 1
    nuevo_producto = {
        "id": nuevo_id,
        "nombre": nuevo["nombre"],
        "precio": nuevo["precio"]
    }
    productos.append(nuevo_producto)
    return jsonify({"mensaje": "Producto agregado correctamente"}), 201

# DELETE /productos/<id> → eliminar producto
@app.route('/productos/<int:id>', methods=['DELETE'])
def eliminar_producto(id):
    global productos
    producto = next((p for p in productos if p["id"] == id), None)
    if producto:
        productos = [p for p in productos if p["id"] != id]
        return jsonify({"mensaje": "Producto eliminado correctamente"})
    return jsonify({"error": "Producto no encontrado"}), 404

if __name__ == '__main__':
    app.run(debug=True)

