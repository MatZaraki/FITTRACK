import pytest

import app as fittrack


@pytest.fixture
def client():
    fittrack.app.config["TESTING"] = True
    fittrack.users.clear()
    fittrack.user_profiles.clear()
    with fittrack.app.test_client() as c:
        yield c


def cadastrar_e_entrar(client, usuario="ana", senha="segredo"):
    client.post("/cadastro", data={"username": usuario, "password": senha, "age": "30", "sex": "F"})
    return client.post("/login", data={"username": usuario, "password": senha})


def test_calculo_imc():
    assert fittrack.calcular_imc(70, 175) == 22.86
    assert fittrack.calcular_imc(70, 0) == 0
    assert fittrack.classificar_imc(22.86) == "Peso normal"
    assert fittrack.classificar_imc(31) == "Obesidade"


def test_calorias():
    assert fittrack.calcular_calorias("Taekwondo", 30) == 468.5
    assert fittrack.calcular_calorias("Atividade inexistente", 30) == 0


def test_dashboard_exige_login(client):
    assert client.get("/dashboard").status_code == 302


def test_cadastro_login_e_senha_com_hash(client):
    resposta = cadastrar_e_entrar(client)
    assert resposta.headers["Location"] == "/dashboard"
    assert fittrack.users["ana"]["password"] != "segredo"


def test_login_com_senha_errada(client):
    cadastrar_e_entrar(client)
    client.get("/logout")
    resposta = client.post("/login", data={"username": "ana", "password": "errada"})
    assert "inválidos" in resposta.get_data(as_text=True)


def test_usuario_duplicado(client):
    cadastrar_e_entrar(client)
    resposta = client.post("/cadastro", data={"username": "ana", "password": "x", "age": "20"})
    assert "já existe" in resposta.get_data(as_text=True)


def test_registrar_exercicio_e_refeicao(client):
    cadastrar_e_entrar(client)
    client.post("/dashboard", data={"exercise_type": "Vôlei", "duration": "60"})
    client.post("/registro_refeicoes", data={"refeicao": "Arroz", "calorias": "200", "tipo_refeicao": "Almoço"})
    perfil = fittrack.user_profiles["ana"]
    assert perfil["exercise_log"][0]["calories_burned"] == 364
    assert perfil["refeicoes"][0]["refeicao"] == "Arroz"


def test_entrada_invalida_nao_quebra(client):
    cadastrar_e_entrar(client)
    resposta = client.post("/dashboard", data={"calculate_imc": "1", "weight": "abc", "height": ""})
    assert resposta.status_code == 302
