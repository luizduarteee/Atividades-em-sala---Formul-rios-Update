from flask import Flask, request, jsonify, render_template
import dados

biblioteca = dados.carregar_do_arquivo()

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return render_template('index.html', meuhtml=biblioteca)

@app.route('/biblioteca')
def biblio():
    return render_template('biblioteca.html', meuhtml=biblioteca)

@app.route('/novo-livro', methods=['GET', 'POST'])
def novo_livro():

    if request.method == 'POST':

        livro = {
            'isbn': request.form['isbn'],
            'titulo': request.form['titulo'],
            'autor': request.form['autor'],
            'genero': request.form['genero'],
            'ano_publicacao': request.form['ano_publicacao'],
            'editora': request.form['editora'],
            'paginas': request.form['paginas'],
            'status': request.form['status'],
            'localizacao': request.form['localizacao']
        }

        biblioteca.append(livro)

        dados.salvar_no_arquivo(biblioteca)

        return render_template('index.html', meuhtml=biblioteca)

    return render_template('form_livro.html')

@app.route('/editar/<isbn>', methods=['GET', 'POST'])
def editar_livro(isbn):

    livro = None

    for l in biblioteca:
        if l['isbn'] == isbn:
            livro = l
            break

    if livro is None:
        return "Livro não encontrado"

    if request.method == 'POST':
        livro['titulo'] = request.form['titulo']
        livro['autor'] = request.form['autor']
        livro['genero'] = request.form['genero']

        dados.salvar_no_arquivo(biblioteca)

        return render_template('index.html', meuhtml=biblioteca)

    return render_template('editar_livro.html', livro=livro)

@app.route('/api/biblioteca', methods=['GET', 'POST'])
@app.route('/api/biblioteca/<isbn>', methods=['GET', 'DELETE', 'PUT'])
def func_biblioteca(isbn=None): 
 pass

if __name__ == '__main__':
    app.run(debug=True)