from flask import Flask, render_template, request, redirect, url_for
import json, hashlib, os

app = Flask(__name__)
DB_FILE = "users.json"

# Funções para carregar/salvar usuários
def load_users():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(DB_FILE, "w") as f:
        json.dump(users, f, indent=4)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Página inicial -> Login
@app.route("/")
def home():
    return render_template("login.html")

# Login
@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]
    users = load_users()
    if username in users and users[username] == hash_password(password):
        return f"<h2>Bem-vindo, {username}!</h2>"
    return "<h2>Usuário ou senha incorretos!</h2><a href='/'>Tentar novamente</a>"

# Página de cadastro
@app.route("/register")
def register_page():
    return render_template("register.html")

# Cadastro (recebe os dados do formulário)
@app.route("/register", methods=["POST"])
def register():
    username = request.form["username"]
    password = request.form["password"]
    users = load_users()
    if username in users:
        return "<h2>Usuário já existe!</h2><a href='/register'>Tentar novamente</a>"
    users[username] = hash_password(password)
    save_users(users)
    return "<h2>Cadastro realizado com sucesso!</h2><a href='/'>Fazer login</a>"

if __name__ == "__main__":
    app.run(debug=True)