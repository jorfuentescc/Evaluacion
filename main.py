from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/ejercicio1")
def ejercicio1():
    return render_template("ejercicio1.html")


@app.route("/procesar1", methods=["POST"])
def procesar1():

    n1 = float(request.form["nota1"])
    n2 = float(request.form["nota2"])
    n3 = float(request.form["nota3"])
    asistencia = float(request.form["asistencia"])

    promedio = round((n1 + n2 + n3) / 3, 1)

    if promedio >= 40 and asistencia >= 75:
        estado = "APROBADO"
    else:
        estado = "REPROBADO"

    return render_template(
        "resultado1.html",
        promedio=promedio,
        asistencia=asistencia,
        estado=estado
    )


@app.route("/ejercicio2")
def ejercicio2():
    return render_template("ejercicio2.html")


@app.route("/procesar2", methods=["POST"])
def procesar2():

    nombre1 = request.form["nombre1"].strip()
    nombre2 = request.form["nombre2"].strip()
    nombre3 = request.form["nombre3"].strip()

    nombres = [nombre1, nombre2, nombre3]

    nombre_largo = max(nombres, key=len)
    cantidad = len(nombre_largo)

    return render_template(
        "ejercicio2.html",
        resultado=True,
        nombre=nombre_largo,
        cantidad=cantidad
    )


if __name__ == "__main__":
    app.run(debug=True)