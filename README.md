# FITTRACK

Aplicativo web de saúde feito com Flask: cadastro e login, dashboard com IMC, registro de exercícios e refeições, controle e feedback.

## Como rodar

```bash
pip install -r requirements.txt
python app.py
```

Abra http://127.0.0.1:5000 no navegador. Para ativar o modo de depuração enquanto desenvolve, rode com `FLASK_DEBUG=1`.

> Os dados ficam só na memória: ao reiniciar o servidor, usuários e registros são apagados.
