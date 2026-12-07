# FITTRACK

Aplicativo web de acompanhamento de saúde feito com **Python + Flask**.

## Funcionalidades

- Cadastro e login de usuários (senhas guardadas com hash)
- Registro de exercícios com estimativa de calorias gastas (36 atividades)
- Cálculo e classificação do IMC
- Registro de refeições por tipo (café, almoço, jantar…)
- Controle de consumo de água e registro de humor
- Página de feedback

## Tecnologias

Python 3 · Flask · Jinja2 · HTML/CSS/JavaScript

## Como rodar

```bash
git clone https://github.com/MatZaraki/FITTRACK.git
cd FITTRACK
python -m venv .venv
# Windows: .venv\Scripts\activate   |   Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Abra http://127.0.0.1:5000 no navegador.

### Configuração (opcional)

| Variável      | Para que serve                                                         |
|---------------|------------------------------------------------------------------------|
| `SECRET_KEY`  | Chave das sessões. Defina uma fixa se for publicar o app.             |
| `FLASK_DEBUG` | Use `1` para ativar o modo de depuração enquanto desenvolve.           |

## Testes

```bash
pip install -r requirements-dev.txt
pytest
```

## Estrutura

```
FITTRACK/
├── app.py              # rotas e regras de negócio
├── templates/          # páginas HTML (Jinja2)
├── tests/              # testes automatizados
└── requirements.txt
```

## Limitações conhecidas

Os dados ficam só na memória: ao reiniciar o servidor, usuários e registros são apagados. O próximo passo natural é guardar tudo num banco de dados (SQLite, por exemplo).
