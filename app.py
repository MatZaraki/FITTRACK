"""FITTRACK - aplicativo web de acompanhamento de saúde.

Cadastro e login de usuários, registro de exercícios com estimativa de
calorias, cálculo de IMC, registro de refeições, controle de água e feedback.

Os dados ficam em memória: ao reiniciar o servidor, tudo é apagado.
"""

import os
import secrets
import subprocess
import sys
from functools import wraps
from pathlib import Path

try:
    from flask import Flask, flash, redirect, render_template, request, session, url_for
except ImportError:
    if __name__ != "__main__":
        raise
    # Rodando pelo botão ▶️ do VS Code sem o Flask: instala e reinicia o app.
    print("Instalando o Flask (só na primeira vez)...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r",
                           str(Path(__file__).resolve().parent / "requirements.txt")])
    sys.exit(subprocess.call([sys.executable, *sys.argv]))

from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

# ---------------------------------------------------------------------------
# Dados em memória
# ---------------------------------------------------------------------------
users = {}          # username -> {"password": hash}
user_profiles = {}  # username -> perfil (idade, sexo, objetivos, registros)

# Média de calorias gastas por hora em cada atividade.
# É a única fonte desses valores: a página do dashboard monta a lista a partir daqui.
CALORIAS_POR_HORA = {
    "Pular corda": 1074,
    "Corrida (12 km/h)": 1074,
    "Taekwondo": 937,
    "Natação (ritmo intenso)": 892,
    "Subir degraus": 819,
    "Corrida (8 km/h)": 755,
    "Basquete": 728,
    "Futebol americano": 728,
    "Tênis": 728,
    "Patinação": 683,
    "Aeróbica (alto impacto)": 664,
    "Mochilão (com trilha)": 637,
    "Patinação no gelo": 637,
    "Squash": 637,
    "Esqui": 619,
    "Trilha": 546,
    "Remo (na máquina)": 546,
    "Esqui aquático": 546,
    "Natação (ritmo leve ou moderado)": 528,
    "Hidroginástica": 501,
    "Aeróbica (baixo impacto)": 455,
    "Aparelho elíptico (moderado)": 455,
    "Levantamento de peso": 455,
    "Softbol ou beisebol": 455,
    "Golfe (carregando os tacos)": 391,
    "Esqui (descida)": 391,
    "Caminhada (6 km/h)": 391,
    "Ciclismo (leve, por lazer)": 364,
    "Vôlei": 364,
    "Power Yoga": 364,
    "Canoagem": 319,
    "Boliche": 273,
    "Dança de salão": 273,
    "Tai chi": 273,
    "Caminhada (4 km/h)": 255,
    "Hatha Yoga": 228,
}


# ---------------------------------------------------------------------------
# Regras de negócio
# ---------------------------------------------------------------------------
def calcular_imc(peso_kg, altura_cm):
    """Retorna o IMC com 2 casas decimais, ou 0 se a altura for inválida."""
    if altura_cm <= 0:
        return 0
    return round(peso_kg / ((altura_cm / 100) ** 2), 2)


def classificar_imc(imc):
    """Classificação do IMC segundo a OMS."""
    if imc < 18.5:
        return "Abaixo do peso"
    if imc < 25:
        return "Peso normal"
    if imc < 30:
        return "Sobrepeso"
    return "Obesidade"


def calcular_calorias(atividade, minutos):
    """Estimativa de calorias gastas numa atividade durante `minutos`."""
    return round(CALORIAS_POR_HORA.get(atividade, 0) * minutos / 60, 2)


def ler_numero(campo, tipo=float):
    """Lê um número do formulário; retorna None se vier vazio ou inválido."""
    try:
        return tipo(request.form.get(campo, ""))
    except (TypeError, ValueError):
        return None


# ---------------------------------------------------------------------------
# Autenticação
# ---------------------------------------------------------------------------
def login_obrigatorio(view):
    """Redireciona para o login se não houver usuário na sessão."""
    @wraps(view)
    def wrapper(*args, **kwargs):
        if session.get("username") not in users:
            session.clear()
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapper


def usuario_atual():
    return session["username"], user_profiles[session["username"]]


# ---------------------------------------------------------------------------
# Rotas
# ---------------------------------------------------------------------------
@app.route("/")
def welcome():
    return render_template("welcome.html")


@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        idade = ler_numero("age", int)

        if not username or not password:
            return render_template("cadastro.html", error="Preencha usuário e senha.")
        if username in users:
            return render_template("cadastro.html", error="Esse usuário já existe.")
        if idade is None or not 0 < idade < 130:
            return render_template("cadastro.html", error="Informe uma idade válida.")

        users[username] = {"password": generate_password_hash(password)}
        user_profiles[username] = {
            "age": idade,
            "sex": request.form.get("sex", ""),
            "health_goals": request.form.get("health_goals", ""),
            "exercise_log": [],
            "refeicoes": [],
        }
        flash("Cadastro feito! Agora é só entrar.")
        return redirect(url_for("login"))

    return render_template("cadastro.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if username in users and check_password_hash(users[username]["password"], password):
            session.clear()
            session["username"] = username
            return redirect(url_for("dashboard"))
        return render_template("login.html", error="Usuário ou senha inválidos.")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("welcome"))


@app.route("/dashboard", methods=["GET", "POST"])
@login_obrigatorio
def dashboard():
    username, perfil = usuario_atual()

    if request.method == "POST":
        if "calculate_imc" in request.form:
            peso = ler_numero("weight")
            altura = ler_numero("height")
            if peso and altura and peso > 0 and altura > 0:
                perfil["imc"] = calcular_imc(peso, altura)
            else:
                flash("Informe peso e altura válidos.")

        elif "exercise_type" in request.form:
            atividade = request.form.get("exercise_type")
            minutos = ler_numero("duration", int)
            if atividade in CALORIAS_POR_HORA and minutos and minutos > 0:
                perfil["exercise_log"].append({
                    "type": atividade,
                    "duration": minutos,
                    "calories_burned": calcular_calorias(atividade, minutos),
                })
            else:
                flash("Escolha uma atividade e informe a duração em minutos.")

        return redirect(url_for("dashboard"))

    return render_template(
        "dashboard.html",
        username=username,
        user_profile=perfil,
        classify_imc=classificar_imc,
        atividades=CALORIAS_POR_HORA,
    )


@app.route("/registro_refeicoes", methods=["GET", "POST"])
@login_obrigatorio
def registro_refeicoes():
    username, perfil = usuario_atual()

    if request.method == "POST":
        refeicao = request.form.get("refeicao", "").strip()
        calorias = ler_numero("calorias", int)
        if refeicao and calorias is not None and calorias >= 0:
            perfil["refeicoes"].append({
                "refeicao": refeicao,
                "calorias": calorias,
                "tipo_refeicao": request.form.get("tipo_refeicao", ""),
            })
        else:
            flash("Informe a refeição e as calorias.")
        return redirect(url_for("registro_refeicoes"))

    return render_template("registro_refeicoes.html", username=username, user_profile=perfil)


@app.route("/controle")
def mostrar_controle():
    return render_template("controle.html")


@app.route("/feedback")
def feedback():
    return render_template("feedback.html")


if __name__ == "__main__":
    import threading
    import webbrowser

    endereco = "http://127.0.0.1:5000"
    print(f"\nFITTRACK rodando em {endereco}  (para fechar: Ctrl+C aqui no terminal)\n")
    if os.environ.get("WERKZEUG_RUN_MAIN") != "true":  # evita abrir duas abas no modo debug
        threading.Timer(1.5, webbrowser.open, args=[endereco]).start()
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
