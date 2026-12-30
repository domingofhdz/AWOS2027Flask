from flask import Flask, request # require
app = Flask(__name__) # $app

import mysql.connector

import os

from flask import render_template

bdHost = os.getenv("BD_HOST")
bdName = os.getenv("BD_NAME")
bdPass = os.getenv("BD_PASS")
bdUsr  = os.getenv("BD_USR")

@app.route("/")
def index():
    return render_template("index.html")

# C
@app.route("/categoria", methods=["POST"])
def crearCategoria():
    idc    = request.form["id"]
    nombre = request.form["nombre"]
    return "agregar"

# R
@app.route("/categorias", methods=["GET"])
def leerCategorias():
    mydb = mysql.connector.connect(
        host=bdHost,
        user=bdUsr,
        password=bdPass,
        database=bdName
    )

    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM categorias")
    myresult = mycursor.fetchall()

    return myresult

# UD
@app.route("/categorias/<id>", methods=["PUT", "DELETE"])
def modificarEliminarCategoria(id=0):
    if request.method == "PUT":
        datos = request.get_json()
        return "modificar"

    return "eliminar"
