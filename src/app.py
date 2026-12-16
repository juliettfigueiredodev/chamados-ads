from flask import Flask, request

app = Flask(__name__)

'''
    Variáveis para salvar os dados do chamado -- TEMPORÁRIO
'''

chamados = []
proximo_id = 1

''' 
    ROTAS DA APLICAÇÃO
 '''

@app.get('/')
def inicio():
    ''' Rota inicial da aplicação '''
    return {
        "mensagem": "API de chamados em funcionamento"
    }


@app.post('/chamados')
def create_chamado():
    ''' Salva o chamado '''
    # declara variaveis globais
    global chamados
    global proximo_id

    #obtem conteudo enviado via POST --> precisa importar o request
    chamado = request.get_json()

    #adiciona um id ao chamado
    chamado["id"] = proximo_id

    
    #adiciona o novo chamado a lista de chamados
    chamados.append(chamado)

    #incrementa o proximo id
    proximo_id += 1

    return {
        "status": "Aberto",
        "chamado": chamado
    }, 201

@app.get('/chamados')
def get_chamados():
    global chamados
    return chamados

@app.get('/chamados/<int:chamado_id>')
def get_chamado_by_id(chamado_id):
    ''' Retorna o chamado o qual o id == chamado_id '''
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200
    
    return {"message": "Chamado não encontrado"}, 404