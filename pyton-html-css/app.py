# INSTALAR UM PROGRAMA NO TERMINAL.
# pip install flask

from flask import Flask, render_template

# FUNÇÃO PARA CHAMAR O ARQUIVO PRINCIPAL.
app = Flask(__name__)
@app.route('/')
def home():
    return render_template('index.html')
# O ENDEREÇO MUDOU PARA 127.0.0:5000/sobre.
@app.route('/sobre')
def sobre():
    # CARREGA A PÁGINA sobre.html
    return render_template('sobre.html')

# O ENDEREÇO MUDOU PARA 127.0.0:5000/sobre.
@app.route('/servico')
def servico():
    # CARREGA A PÁGINA sobre.html
    return render_template('servico.html')

# FUNÇÃO PARA EXECUTAR O ARQUIVO PYTON (app.py).
if __name__== '__main__':
    app.run(debug=True)