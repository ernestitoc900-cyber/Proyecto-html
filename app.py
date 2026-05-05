from flask import Flask, render_template, request
from entidades.number import Number
from entidades.adivina import Adivina

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/par")
def par():
    return render_template("par.html", resultado=None)

@app.route("/es_par", methods=["POST"])
def es_par():
    try:
        valor = int(request.form.get("valor"))
        number = Number(valor)
        resultado = number.es_par()
        return render_template("par.html", resultado = resultado)
    except(ValueError):
        return render_template("par.html", resultado = None)

@app.route("/adivina")
def adivina():
    return render_template("adivina.html", resultado = None)

@app.route("/numero_adivinado", methods=["POST"])
def numero_adivinado():
    try:
        num = int(request.form.get("num"))
        adivina_num = Adivina(num)
        resultado = adivina_num.numero_adivinado()
        return render_template("adivina.html", resultado = resultado[0], numero_random = resultado[1])
    except(ValueError):
        return render_template("adivina.html", resultado = None)
        

if __name__ == "__main__":
    app.run()