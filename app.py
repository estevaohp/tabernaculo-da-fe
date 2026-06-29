from datetime import datetime, timedelta
import os
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from flask import Flask, render_template, request, redirect, session, url_for
from functools import wraps

app = Flask(__name__)

# =========================
# CONFIGURAÇÕES
# =========================

app.secret_key = os.environ.get("SECRET_KEY", "tabernaculo_da_fe_2026")
app.permanent_session_lifetime = timedelta(minutes=30)

# =========================
# CONTROLE DE LOGIN
# =========================

login_tentativas = {}

# =========================
# DECORATOR LOGIN
# =========================

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "usuario" not in session:
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function


# =========================
# PÁGINAS PÚBLICAS
# =========================

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/historico")
def historico():
    return render_template("historico.html")


@app.route("/doutrina")
def doutrina():
    return render_template("doutrina.html")


@app.route("/contato", methods=["GET", "POST"])
def contato():

    if request.method == "POST":

        nome = request.form["nome"]
        email = request.form["email"]
        telefone = request.form["telefone"]
        assunto = request.form["assunto"]

        mensagem = request.form.get("mensagem", "")

        conn = sqlite3.connect("database/igreja.db")
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO contatos
            (nome, email, telefone, assunto, mensagem)
            VALUES (?, ?, ?, ?, ?)
        """, (nome, email, telefone, assunto, mensagem))

        conn.commit()
        conn.close()

        return redirect(url_for("contato"))

    return render_template("contato.html")


# =========================
# PEDIDO DE ORAÇÃO
# =========================

@app.route("/pedido-oracao", methods=["POST"])
def pedido_oracao():

    nome = request.form["nome"]
    telefone = request.form["telefone"]
    pedido = request.form["pedido"]

    conn = sqlite3.connect("database/igreja.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO pedidos_oracao
        (nome, telefone, pedido)
        VALUES (?, ?, ?)
    """, (nome, telefone, pedido))

    conn.commit()
    conn.close()

    return redirect(url_for("index"))


# =========================
# LOGIN ADMIN
# =========================

@app.route("/admin/login", methods=["GET", "POST"])
def login():

    ip = request.remote_addr
    agora = datetime.now()

    # bloqueio por IP
    if ip in login_tentativas:
        tentativas, bloqueado_ate = login_tentativas[ip]

        if bloqueado_ate and agora < bloqueado_ate:
            return render_template(
                "login.html",
                erro="Muitas tentativas. Tente novamente mais tarde."
            )

        if bloqueado_ate and agora > bloqueado_ate:
            login_tentativas[ip] = (0, None)

    if request.method == "POST":

        usuario = request.form["usuario"]
        senha = request.form["senha"]

        conn = sqlite3.connect("database/igreja.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT senha FROM usuarios WHERE usuario = ?",
            (usuario,)
        )

        resultado = cursor.fetchone()
        conn.close()

        # usuário não existe
        if not resultado:
            tentativas, bloqueado_ate = login_tentativas.get(ip, (0, None))
            tentativas += 1

            if tentativas >= 5:
                bloqueado_ate = agora + timedelta(minutes=10)
                tentativas = 0

            login_tentativas[ip] = (tentativas, bloqueado_ate)

            return render_template("login.html", erro="Usuário ou senha inválidos")

        # login correto
        if check_password_hash(resultado[0], senha):

            login_tentativas.pop(ip, None)

            session.permanent = True
            session["usuario"] = usuario

            return redirect("/admin")

        # senha errada
        tentativas, bloqueado_ate = login_tentativas.get(ip, (0, None))
        tentativas += 1

        if tentativas >= 5:
            bloqueado_ate = agora + timedelta(minutes=10)
            tentativas = 0

        login_tentativas[ip] = (tentativas, bloqueado_ate)

        return render_template("login.html", erro="Usuário ou senha inválidos")

    return render_template("login.html")


@app.route("/admin/logout")
def logout():
    session.pop("usuario", None)
    return redirect(url_for("login"))


# =========================
# ADMIN
# =========================

@app.route("/admin")
@login_required
def admin():
    return render_template("admin.html")


# =========================
# PEDIDOS DE ORAÇÃO
# =========================

@app.route("/admin/pedidos")
@login_required
def listar_pedidos():

    conn = sqlite3.connect("database/igreja.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, nome, telefone, pedido, data_envio
        FROM pedidos_oracao
        ORDER BY data_envio DESC
    """)

    pedidos = cursor.fetchall()
    conn.close()

    return render_template("admin_pedidos.html", pedidos=pedidos)


@app.route("/admin/excluir-pedido/<int:id>")
@login_required
def excluir_pedido(id):

    conn = sqlite3.connect("database/igreja.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM pedidos_oracao WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("listar_pedidos"))


# =========================
# CONTATOS
# =========================

@app.route("/admin/contatos")
@login_required
def listar_contatos():

    conn = sqlite3.connect("database/igreja.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, nome, email, telefone,
               assunto, mensagem, data_envio
        FROM contatos
        ORDER BY data_envio DESC
    """)

    contatos = cursor.fetchall()
    conn.close()

    return render_template("admin_contatos.html", contatos=contatos)


# =========================
# AVISOS
# =========================

@app.route("/admin/avisos")
@login_required
def listar_avisos():

    conn = sqlite3.connect("database/igreja.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, titulo, mensagem, data_criacao
        FROM avisos
        ORDER BY data_criacao DESC
    """)

    avisos = cursor.fetchall()
    conn.close()

    return render_template("admin_avisos.html", avisos=avisos)


# =========================
# TESTE
# =========================

@app.route("/teste")
def teste():
    return "Funcionando!"


# =========================
# EXECUÇÃO
# =========================

if __name__ == "__main__":
    app.run(debug=True)