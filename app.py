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
@app.route("/categorias/<int:idc>")
def index(idc=0):
    categorias = (("",""))

    if idc > 0:
        mydb = mysql.connector.connect(
            host=bdHost,
            user=bdUsr,
            password=bdPass,
            database=bdName
        )
        mycursor = mydb.cursor()
        sql = "SELECT * FROM categorias WHERE id = %s"
        val = (idc,)
        mycursor.execute(sql, val)
        categorias = mycursor.fetchall()

    return render_template("index.html", categoria=categorias[0])

# C
@app.route("/categoria", methods=["POST"])
def crearCategoria():
    idc    = request.form["id"]
    nombre = request.form["nombre"]

    mydb = mysql.connector.connect(
        host=bdHost,
        user=bdUsr,
        password=bdPass,
        database=bdName
    )
    mycursor = mydb.cursor()
    sql = "INSERT INTO categorias (nombre) VALUES (%s)"
    val = (nombre,)
    mycursor.execute(sql, val)
    mydb.commit()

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
@app.route("/categorias/<idc>", methods=["PUT", "DELETE"])
def modificarEliminarCategoria(idc=0):
    if request.method == "PUT":
        datos = request.get_json()

        mydb = mysql.connector.connect(
            host=bdHost,
            user=bdUsr,
            password=bdPass,
            database=bdName
        )
        mycursor = mydb.cursor()
        sql = "UPDATE categorias SET nombre = %s WHERE id = %s"
        val = (datos["nombre"], datos["id"])
        mycursor.execute(sql, val)
        mydb.commit()

        return "modificar"

    mydb = mysql.connector.connect(
        host=bdHost,
        user=bdUsr,
        password=bdPass,
        database=bdName
    )
    mycursor = mydb.cursor()
    sql = "DELETE FROM categorias WHERE id = %s"
    val = (idc,)
    mycursor.execute(sql, val)
    mydb.commit()

    return "eliminar"
