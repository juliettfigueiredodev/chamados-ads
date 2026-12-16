from flask import Flask, request
from flasgger import Swagger, swag_from

#cria a aplicação flask (API)
app = Flask(__name__)

#cria a interface da documentação da API

swagger = Swagger(app, template={
    "swagger": "2.0", 
    "info": {
    "title": "API de chamados",
    "version": "0.1",
    "description": "Projeto da disciplina ADS0021"
}})

'''
    Variáveis para salvar os dados do chamado -- TEMPORÁRIO
'''

chamados = []
proximo_id = 1

''' 
    ROTAS DA APLICAÇÃO
 '''

@app.get('/')
@swag_from('docs_rotas/inicio.yml')
def inicio():
    ''' Rota inicial da aplicação '''
    return {
        "mensagem": "API de chamados em funcionamento"
    }, 200


@app.post('/chamados')
@swag_from('docs_rotas/create_chamado.yml')
def create_chamado():

    # declara variaveis globais
    global chamados
    global proximo_id

    #obtem conteudo enviado via POST --> precisa importar o request
    chamado = request.get_json()

    #adiciona um id ao chamado
    chamado["id"] = proximo_id

    #adiciona o status inicial
    chamado["status"] = "Aberto"
    
    #adiciona o novo chamado a lista de chamados
    chamados.append(chamado)

    #incrementa o proximo id
    proximo_id += 1

    return {
        "message": "Chamado criado",
        "chamado": chamado
    }, 201

@app.get('/chamados')
@swag_from('docs_rotas/read_chamados.yml')
def read_chamados():
    global chamados
    return chamados

@app.get('/chamados/<int:chamado_id>')
@swag_from('docs_rotas/read_chamado_by_id.yml')
def read_chamado_by_id(chamado_id):
    ''' Retorna o chamado o qual o id == chamado_id '''
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200
    
    return {"message": "Chamado não encontrado"}, 404


@app.put('/chamados/<int:chamado_id>')
@swag_from('docs_rotas/update_chamado.yml')
def update_chamado(chamado_id):
    #Localizar o chamado que o usuario quer editar
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            
            #obtem os dados do cliente
            dados = request.get_json()

            #atualiza as informações
            dados["id"] = chamado_id
            chamados[indice] = dados

            #retorna o resultado
            return {
                "message": "Chamado editado",
                "chamado": dados
                }, 200

        
    return {"message": "Chamado não encontrado"}, 404


@app.delete('/chamados/<int:chamado_id>')
@swag_from('docs_rotas/delete_chamado.yml')
def delete_chamado(chamado_id):
    #Localizar o chamado a ser deletado
    for indice, chamado in enumerate(chamados):
        if chamado['id'] == chamado_id:
            #Excluir chamado da lista
            chamados.pop(indice)
            return {
                "message": "Chamado removido com sucesso!"
            }, 200

    return {"message": "Chamado não encontrado"}, 404

if __name__ == '__main__':
    app.run(debug=True)