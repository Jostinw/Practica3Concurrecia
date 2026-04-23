from flask import Flask, render_template, request, jsonify
from logic.taquilla import run_taquilla
from logic.gimnasio import run_gimnasio
from logic.panaderia import run_panaderia
from logic.tablon import run_tablon
from logic.encuentro import run_encuentro

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/ejercicio1", methods=["POST"])
def api_ejercicio1():
    data = request.get_json() or {}
    use_mutex = data.get("use_mutex", True)
    n_hilos = int(data.get("n_hilos", 5))
    m_ventas = int(data.get("m_ventas", 1000000))
    result = run_taquilla(use_mutex, n_hilos, m_ventas)
    return jsonify(result)

@app.route("/api/ejercicio2", methods=["POST"])
def api_ejercicio2():
    data = request.get_json() or {}
    n_maquinas = int(data.get("n_maquinas", 3))
    n_atletas = int(data.get("n_atletas", 8))
    result = run_gimnasio(n_maquinas, n_atletas)
    return jsonify(result)

@app.route("/api/ejercicio3", methods=["POST"])
def api_ejercicio3():
    data = request.get_json() or {}
    capacidad_vitrina = int(data.get("capacidad_vitrina", 10))
    total_panes = int(data.get("total_panes", 20))
    result = run_panaderia(capacidad_vitrina, total_panes)
    return jsonify(result)

@app.route("/api/ejercicio4", methods=["POST"])
def api_ejercicio4():
    data = request.get_json() or {}
    n_estudiantes = int(data.get("n_estudiantes", 10))
    n_profesores = int(data.get("n_profesores", 2))
    result = run_tablon(n_estudiantes, n_profesores)
    return jsonify(result)

@app.route("/api/ejercicio5", methods=["POST"])
def api_ejercicio5():
    data = request.get_json() or {}
    n_hilos = int(data.get("n_hilos", 5))
    result = run_encuentro(n_hilos)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
