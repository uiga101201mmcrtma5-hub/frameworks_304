from flask import Flask
app = Flask(__name__)
@app.route("/")
def inicio():
    return """<a href="/acerca">"ACERCA</A>
            <a href="/acerca">"NOSOTROS"</A>
             """
@app.route("/ACERCA")
def acerca():
    return "<h1>Este es el apartado de acerca</h1>"
@app.route("/nosotros")
def nosotros():
    return"<h1>Este es el apartado de nosotros</h1>"
