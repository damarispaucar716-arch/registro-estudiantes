import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def evaluar_estudiante(datos):
    nombre = datos["nombre"].strip()
    apellido = datos["apellido"].strip()
    medio = float(datos["medio"])
    fin = float(datos["fin"])
    asistencia = float(datos["asistencia"])

    estudiante = {
        "nombre": nombre,
        "apellido": apellido,
        "medio": medio,
        "fin": fin,
        "asistencia": asistencia,
        "promedio": None,
        "recuperacion": None,
        "promedio_final": None,
        "estado": "",
        "motivo": ""
    }

    if asistencia < 75:
        estudiante["estado"] = "Reprueba"
        estudiante["motivo"] = "Por faltas: asistencia menor al 75 %."
    else:
        promedio = (medio + fin) / 2
        estudiante["promedio"] = round(promedio, 2)
        if promedio < 4:
            estudiante["estado"] = "Reprueba"
            estudiante["motivo"] = "Por notas: promedio menor a 4."
            estudiante["promedio_final"] = round(promedio, 2)
        elif promedio >= 7:
            estudiante["estado"] = "Aprueba"
            estudiante["motivo"] = "Por notas de medio ciclo y fin de ciclo."
            estudiante["promedio_final"] = round(promedio, 2)
        else:
            recuperacion = float(datos["recuperacion"])
            nuevo_promedio = (promedio + recuperacion) / 2
            estudiante["recuperacion"] = recuperacion
            estudiante["promedio_final"] = round(nuevo_promedio, 2)
            if nuevo_promedio >= 7:
                estudiante["estado"] = "Aprueba"
                estudiante["motivo"] = "Por notas, después del examen de recuperación."
            else:
                estudiante["estado"] = "Reprueba"
                estudiante["motivo"] = "Por notas, después del examen de recuperación."
    return estudiante

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/evaluar", methods=["POST"])
def evaluar():
    try:
        datos = request.get_json(force=True)
        for campo in ("nombre", "apellido", "medio", "fin", "asistencia"):
            if campo not in datos or str(datos[campo]).strip() == "":
                return jsonify(error=f"El campo {campo} es obligatorio."), 400
        asistencia = float(datos["asistencia"])
        medio, fin = float(datos["medio"]), float(datos["fin"])
        if not (0 <= asistencia <= 100):
            return jsonify(error="La asistencia debe estar entre 0 y 100."), 400
        if not (0 <= medio <= 10 and 0 <= fin <= 10):
            return jsonify(error="Las notas deben estar entre 0 y 10."), 400
        promedio = (medio + fin) / 2
        if asistencia >= 75 and 4 <= promedio < 7:
            if datos.get("recuperacion", "") == "":
                return jsonify(error="Este estudiante necesita una nota de recuperación."), 400
            recuperacion = float(datos["recuperacion"])
            if not 0 <= recuperacion <= 10:
                return jsonify(error="La nota de recuperación debe estar entre 0 y 10."), 400
        resultado = evaluar_estudiante(datos)
        return jsonify(resultado)
    except (TypeError, ValueError):
        return jsonify(error="Ingrese valores numéricos válidos."), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
