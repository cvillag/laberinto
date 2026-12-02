import os
import secrets

from flask import Flask, abort, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

@app.route("/")
def inicio():

    session["anterior"] = "S1"
    session["tiempo"] = 20
    return render_template("sala1.html",texto="Has logrado abrir la celda y tienes una antorcha. Has de ser rápido porque se ha oido y darán la alarma. Huye y encuentra la salida!")

DERROTA1 = "Te han atrapado, se acabó el tiempo"
DERROTA2 = "Intentaste atravesar una pared, quedaste inconsciente y te atraparon"   

@app.route("/sala1")
def sala1():
    if session["tiempo"] == 0:
        return render_template("derrota.html",mensaje=DERROTA1)
    elif session["anterior"] not in ("S2","S3"):
        return render_template("derrota.html",mensaje=DERROTA2)
    else:
        session["tiempo"] = session["tiempo"] -1
        marca = session["anterior"]
        session["anterior"] = "S1"
        return render_template("sala1.html",marca=marca,texto="Estás en el inicio! Hay que darse prisa y orientarse!")
    
@app.route("/sala2")
def sala2():
    if session["tiempo"] == 0:
        return render_template("derrota.html",mensaje=DERROTA1)
    elif session["anterior"] not in ("S1","S4","S5"):
        return render_template("derrota.html",mensaje=DERROTA2)
    else:
        session["tiempo"] = session["tiempo"] -1
        marca = session["anterior"]
        session["anterior"] = "S2"
        return render_template("sala2.html",marca=marca)

@app.route("/sala3")
def sala3():
    if session["tiempo"] == 0:
        return render_template("derrota.html",mensaje=DERROTA1)
    elif session["anterior"] not in ("S1","S6","S5","S7"):
        return render_template("derrota.html",mensaje=DERROTA2)
    else:
        session["tiempo"] = session["tiempo"] -1
        marca = session["anterior"]
        session["anterior"] = "S3"
        return render_template("sala3.html",marca=marca)
    
@app.route("/sala4")
def sala4():
    if session["tiempo"] == 0:
        return render_template("derrota.html",mensaje=DERROTA1)
    elif session["anterior"] not in ("S2","S5"):
        return render_template("derrota.html",mensaje=DERROTA2)
    else:
        session["tiempo"] = session["tiempo"] -1
        marca = session["anterior"]
        session["anterior"] = "S4"
        return render_template("sala4.html",marca=marca)

@app.route("/sala5")
def sala5():
    if session["tiempo"] == 0:
        return render_template("derrota.html",mensaje=DERROTA1)
    elif session["anterior"] not in ("S2","S3","S4","S6"):
        return render_template("derrota.html",mensaje=DERROTA2)
    else:
        session["tiempo"] = session["tiempo"] -1
        marca = session["anterior"]
        session["anterior"] = "S5"
        return render_template("sala5.html",marca=marca)

@app.route("/sala6")
def sala6():
    if session["tiempo"] == 0:
        return render_template("derrota.html",mensaje=DERROTA1)
    elif session["anterior"] not in ("S3","S7","S5"):
        return render_template("derrota.html",mensaje=DERROTA2)
    else:
        session["tiempo"] = session["tiempo"] -1
        marca = session["anterior"]
        session["anterior"] = "S6"
        return render_template("sala6.html",marca=marca)

@app.route("/sala7")
def sala7():
    if session["tiempo"] == 0:
        return render_template("derrota.html",mensaje=DERROTA1)
    elif session["anterior"] not in ("S3","S6","S8"):
        return render_template("derrota.html",mensaje=DERROTA2)
    else:
        session["tiempo"] = session["tiempo"] -1
        marca = session["anterior"]
        session["anterior"] = "S7"
        return render_template("sala7.html",marca=marca)

@app.route("/sala8")
def sala8():
    if session["tiempo"] == 0:
        return render_template("derrota.html",mensaje=DERROTA1)
    elif session["anterior"] not in ("S7","S9","S10"):
        return render_template("derrota.html",mensaje=DERROTA2)
    else:
        session["tiempo"] = session["tiempo"] -1
        marca = session["anterior"]
        session["anterior"] = "S8"
        return render_template("sala8.html",marca=marca)

@app.route("/sala9")
def sala9():
    if session["tiempo"] == 0:
        return render_template("derrota.html",mensaje=DERROTA1)
    elif session["anterior"] not in ("S8","S10","S11"):
        return render_template("derrota.html",mensaje=DERROTA2)
    else:
        session["tiempo"] = session["tiempo"] -1
        marca = session["anterior"]
        session["anterior"] = "S9"
        return render_template("sala9.html",marca=marca)

@app.route("/sala10")
def sala10():
    if session["tiempo"] == 0:
        return render_template("derrota.html",mensaje=DERROTA1)
    elif session["anterior"] not in ("S8","S9","S11"):
        return render_template("derrota.html",mensaje=DERROTA2)
    else:
        session["tiempo"] = session["tiempo"] -1
        marca = session["anterior"]
        session["anterior"] = "S10"
        return render_template("sala10.html",marca=marca)
    
@app.route("/sala11")
def sala11():
    if session["tiempo"] == 0:
        return render_template("derrota.html",mensaje=DERROTA1)
    elif session["anterior"] not in ("S9","S10","S12"):
        return render_template("derrota.html",mensaje=DERROTA2)
    else:
        session["tiempo"] = session["tiempo"] -1
        marca = session["anterior"]
        session["anterior"] = "S11"
        return render_template("sala11.html",marca=marca)

@app.route("/sala12")
def sala12():
    if session["tiempo"] == 0:
        return render_template("derrota.html",mensaje=DERROTA1)
    elif session["anterior"] not in ("S11"):
        return render_template("derrota.html",mensaje=DERROTA2)
    else:
        session["tiempo"] = session["tiempo"] -1
        marca = session["anterior"]
        session["anterior"] = "S12"
        return render_template("sala12.html",marca=marca)
    
if __name__ == "__main__":
    app.run( port=5000)
