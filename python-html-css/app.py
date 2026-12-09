from datetime import datetime
from flask import Flask, render_template

app = Flask(__name__)

@app.context_processor
def atualizar_data():
    return { "anoAtual": datetime.now().year}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

#adiciona esse app.route(/servico) embaixo do app.route(/sobre)
@app.route('/servicos')
def servico():
    return render_template('servicos.html')

@app.route('/produtos')
def produtos():
    return render_template('produtos.html')
# e antes do if __name__
if __name__ == '__main__':
    app.run(debug=True)