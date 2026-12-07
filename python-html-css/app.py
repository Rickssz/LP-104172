from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

#adiciona esse app.route(/servico) embaixo do app.route(/sobre)
@app.route('/servico')
def servico():
    return render_template('servico.html')
# e antes do if __name__
if __name__ == '__main__':
    app.run(debug=True)