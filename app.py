from flask import Flask, render_template, request
import psycopg2

app = Flask(__name__)

def conectar():
    return psycopg2.connect(
        host = "localhost",
        port = 5432,
        database = "postgres",
        user = "postgres",
        password = "segredo847"
    )

def validar_login(email, senha):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    SELECT nome
    FROM usuario
    WHERE email = %s
    AND senha = %s
""", (email, senha))
    
    resultado = cursor.fetchone()

    cursor.close()
    conexao.close()
    return resultado


@app.route("/")
def login():
    return render_template("login.html")


@app.route("/entrar", methods=["POST"])
def entrar():
    email = request.form["email"]
    senha = request.form["senha"]

    resultado_valido = validar_login(email, senha)

    if resultado_valido:
        return "<h1> Login realizado com sucesso! </h1>"
    else:
        return "<h1> Email ou senha invalidos. </h1>"

if __name__ == "__main__":
    app.run(debug = True)