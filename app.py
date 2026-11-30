from flask import Flask, render_template, request

app = Flask(__name__)

PRECIO_TARRO = 9000

# Usuarios registrados previamente
USUARIOS = {
    "juan": {"clave": "admin", "rol": "administrador"},
    "pepe": {"clave": "user", "rol": "usuario"},
}


# ---------------------------------------------------------------
# FUNCIONES AUXILIARES
# ---------------------------------------------------------------

def obtener_porcentaje_descuento(edad):
    """Menores de 18: 0%. De 18 a 30 años: 15%. Mayores de 30: 25%."""
    if edad < 18:
        return 0
    if edad <= 30:
        return 15
    return 25


def calcular_compra(edad, cantidad):
    """Retorna (total sin descuento, porcentaje, monto de descuento, total a pagar)."""
    total_sin_descuento = cantidad * PRECIO_TARRO
    porcentaje = obtener_porcentaje_descuento(edad)
    descuento = total_sin_descuento * porcentaje // 100
    total_a_pagar = total_sin_descuento - descuento
    return total_sin_descuento, porcentaje, descuento, total_a_pagar


def validar_usuario(nombre, clave):
    """Retorna el mensaje de bienvenida si las credenciales son correctas."""
    usuario = USUARIOS.get(nombre)
    if usuario is not None and usuario["clave"] == clave:
        return f"Bienvenido {usuario['rol'].capitalize()} {nombre}"
    return "Usuario o contraseña incorrectos"


# ---------------------------------------------------------------
# RUTAS
# ---------------------------------------------------------------

@app.route("/")
def index():
    """Menú principal con los dos botones."""
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    datos = {"nombre": "", "edad": "", "cantidad": ""}
    resultado = None
    error = None

    if request.method == "POST":
        datos["nombre"] = request.form.get("nombre", "").strip()
        datos["edad"] = request.form.get("edad", "").strip()
        datos["cantidad"] = request.form.get("cantidad", "").strip()

        if not datos["nombre"]:
            error = "Debes ingresar tu nombre."
        else:
            try:
                edad = int(datos["edad"])
                cantidad = int(datos["cantidad"])
            except ValueError:
                error = "La edad y la cantidad de tarros deben ser números enteros."
            else:
                if not 1 <= edad <= 120:
                    error = "La edad debe estar entre 1 y 120 años."
                elif cantidad < 1:
                    error = "Debes comprar al menos 1 tarro de pintura."
                else:
                    total, porcentaje, descuento, a_pagar = calcular_compra(edad, cantidad)
                    resultado = {
                        "nombre": datos["nombre"],
                        "total_sin_descuento": total,
                        "porcentaje": porcentaje,
                        "descuento": descuento,
                        "total_a_pagar": a_pagar,
                    }

    return render_template("ejercicio1.html",
                           datos=datos, resultado=resultado, error=error)


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    nombre = ""
    mensaje = None

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        clave = request.form.get("clave", "")
        mensaje = validar_usuario(nombre, clave)

    return render_template("ejercicio2.html", nombre=nombre, mensaje=mensaje)


if __name__ == "__main__":
    app.run(debug=True)

# Antonia Leiva Beroiza
# Bimestre 4, IPLACEX