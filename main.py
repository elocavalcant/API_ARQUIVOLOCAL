# PIP INSTALL FLASK 

from flask import Flask, request, make_response, jsonify 

# IMPORTAÇÃO DA BASE DE DADOS 
from bd import Carros 

# ESSE MÓDULO DO FLASK VAI SUBIR A NOSSA API LOCALMENTE 
# VAMOS INSTANCIAR O MODULO FLASK NA NOSSA VARIAVEL APP 
app = Flask('carros')

# METODO 1 - VISUALIZAÇÃO DE DADOS (GET)
# 1- O QUE ESSE METODO VAI FAZER?
# 2- ONDE ELE VAI FAZER?

@app.route('/carrinho', methods= ['GET'])
def get_carros():
    return Carros

# METODO 1.1 - VISUALIZAÇÃO DE DADOS POR ID (GET)
@app.route('/carrinho/<int:id>',methods=['GET'])
def get_carros_id(id):
    for carro in Carros:
        if carro.get('id') == id:
            return jsonify(carro)


# METODO 2 - CRIAR NOVOS REGISTROS (POST)
# Verificar os dados que estão passados na requisição e armazenar na nossa base

@app.route('/carrinho',methods=['POST'])
def criar_carro():
    carro = request.json
    Carros.append(carro)
    return make_response (
        jsonify(
            mensagem = 'Carro cadastrado com sucesso!',
            carrinho = carro
        )
    )

# METODO 3 - DELETAR REGISTROS (DELETE)

@app.route('/carrinho/<int:id>', methods=['DELETE'])
def excluir_carro(id):
    for indice, carro in enumerate(Carros):
        if carro.get('id') == id:
            del Carros[indice]
            return jsonify (
                {'mensagem': "Carro excluido"}
            )
        
        
# METODO 4 - EDITAR REGISTROS

@app.route('/carrinho/<int:id>', methods=['PUT'])
def editar_carro(id):
    carro_alterado = request.get_json()
    for indice, carro in enumerate(Carros):
        if carro.get('id') == id: #verifica se o id do parametro é o mesmo da lista
            Carros[indice].update(carro_alterado)
            return jsonify(
                Carros[indice]
                )


app.run(port=5000, host='localhost', debug=True, use_reloader=False)