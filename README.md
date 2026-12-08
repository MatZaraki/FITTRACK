# FITTRACK

[![Testes](https://github.com/MatZaraki/FITTRACK/actions/workflows/testes.yml/badge.svg)](https://github.com/MatZaraki/FITTRACK/actions/workflows/testes.yml) ![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-framework-555?logo=flask&logoColor=white) [![Licença: MIT](https://img.shields.io/badge/Licen%C3%A7a-MIT-green.svg)](LICENSE)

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

**No VS Code:** abra o `app.py` e clique no botão ▶️. Na primeira vez ele instala o Flask; depois o navegador abre sozinho em http://127.0.0.1:5000.

**No Windows:** dê dois cliques em `Abrir FITTRACK.bat`, ou aperte **Ctrl+Shift+B** no VS Code com esta pasta aberta.

**Manualmente:**

```bash
pip install -r requirements.txt
python app.py
```

Para fechar, aperte **Ctrl+C** no terminal.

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

## Licença

Distribuído sob a licença MIT. Veja o arquivo [LICENSE](LICENSE).
