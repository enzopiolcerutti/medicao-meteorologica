from flask import Flask, request, jsonify, render_template, redirect, url_for
from config import FLASK_DEBUG, FLASK_PORT
from db import (
    init_db, inserir_leitura, listar_leituras, buscar_leitura,
    atualizar_leitura, deletar_leitura, estatisticas, contar_leituras
)

app = Flask(__name__)

with app.app_context():
    init_db()

@app.route('/')
def index():
    leituras = listar_leituras(limite=10)
    dados_estatisticas = estatisticas()
    formato = request.args.get('formato')
    if formato == 'json':
        return jsonify(leituras)
    return render_template('index.html', leituras=leituras, stats=dados_estatisticas)

@app.route('/leituras', methods=['GET'])
def listar():
    formato = request.args.get('formato')
    pagina = int(request.args.get('pagina', 1))
    por_pagina = int(request.args.get('por_pagina', 20))
    offset = (pagina - 1) * por_pagina
    leituras = listar_leituras(limite=por_pagina, offset=offset)
    total = contar_leituras()
    total_paginas = (total + por_pagina - 1) // por_pagina
    if formato == 'json':
        return jsonify({
            'leituras': leituras,
            'total': total,
            'pagina': pagina,
            'total_paginas': total_paginas
        })
    return render_template('historico.html', leituras=leituras, pagina=pagina,
                           total_paginas=total_paginas, total=total)

@app.route('/leituras', methods=['POST'])
def criar():
    dados = request.get_json()
    if not dados:
        return jsonify({'erro': 'JSON inválido'}), 400
    if 'temperatura' not in dados or 'umidade' not in dados:
        return jsonify({'erro': 'Campos temperatura e umidade são obrigatórios'}), 400
    id_novo = inserir_leitura(
        dados['temperatura'],
        dados['umidade'],
        dados.get('pressao'),
        dados.get('localizacao', 'Lab')
    )
    return jsonify({'id': id_novo, 'status': 'criado'}), 201

@app.route('/leituras/<int:id>', methods=['GET'])
def detalhe(id):
    leitura = buscar_leitura(id)
    if not leitura:
        return jsonify({'erro': 'Leitura não encontrada'}), 404
    formato = request.args.get('formato')
    if formato == 'json':
        return jsonify(leitura)
    return render_template('detalhe.html', leitura=leitura)

@app.route('/leituras/<int:id>/editar', methods=['GET'])
def editar(id):
    leitura = buscar_leitura(id)
    if not leitura:
        return jsonify({'erro': 'Leitura não encontrada'}), 404
    return render_template('editar.html', leitura=leitura)

@app.route('/leituras/<int:id>', methods=['PUT'])
def atualizar(id):
    dados = request.get_json()
    if not dados:
        return jsonify({'erro': 'JSON inválido'}), 400
    leitura = buscar_leitura(id)
    if not leitura:
        return jsonify({'erro': 'Leitura não encontrada'}), 404
    atualizar_leitura(id, dados)
    return jsonify({'status': 'atualizado', 'id': id})

@app.route('/leituras/<int:id>', methods=['DELETE'])
def deletar(id):
    leitura = buscar_leitura(id)
    if not leitura:
        return jsonify({'erro': 'Leitura não encontrada'}), 404
    deletar_leitura(id)
    return jsonify({'status': 'deletado', 'id': id})

@app.route('/api/estatisticas', methods=['GET'])
def stats():
    dados = estatisticas()
    return jsonify(dados)

if __name__ == '__main__':
    app.run(debug=FLASK_DEBUG, port=FLASK_PORT)
