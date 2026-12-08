from flask import Flask
app = Flask(__name__)
@app.route("/")
def inicio():
    return """<a href="/suma">"Suma</A>
        <br>
        <a href="/acerca">"Resta"</A>
        <br>
        <a href="/acerca">"Multiplicacion"</A>
        <br>
        <a href="/acerca">"Divicion"</A>
        """
@app.route("/suma")
def sumar():
    n1 = 5
    n2 = 3
    resultado = n1 + n2
    return f"""
     <h1> Suma de dos numeros con flask y jinja</h1>
     <br>
     <h1>{n1} + {n2} = {resultado} </h1>
     """
@app.route("/resta")
def resta():
    n1 = 5
    n2 = 3
    resultado = n1 - n2
    return f"""
     <h1>Resta de dos numeros con flask y jinja</h1>
     <br>
     <h1>{n1} - {n2} = {resultado} </h1>
     """
@app.route("/multiplicacion")
def multiplicacion():
    n1 = 5
    n2 = 3
    resultado = n1 * n2
    return f"""
     <h1>Multiplicacion de dos numeros con flask y jinja</h1>
     <br>
     <h1>{n1} * {n2} = {resultado} </h1>
     """
@app.route("/divicion")
def divicion():
    n1 = 5
    n2 = 3
    resultado = n1 / n2
    return f"""
     <h1>Divicion de dos numeros con flask y jinja</h1>
     <br>
     <h1>{n1} / {n2} = {resultado} </h1>
     """