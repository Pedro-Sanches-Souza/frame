from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
    <h1> sistema de estacionamento </h1>
    <p> primeiro sistema flash do Pedro </p>
    """
if __name__ == "__main__":
    app.run(debug = True)