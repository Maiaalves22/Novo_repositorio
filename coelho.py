from flask import Flask

app = Flask ("Lista de filme")

filmes = ["Watchman", "O Hobbit", "Senhor dos anéis", "Barbite","Era do Gelo"]

@app.route("/")
def home_page(): 
    return "Olá Mundo!"

@app.route("/filmes")
def lista_filmes():
    lista = f""
    for f in filmes:
        lista += f"{f},"
    return lista


app.run(debug=True)


