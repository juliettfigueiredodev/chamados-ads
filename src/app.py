from flask import Flask, request
from flasgger import Swagger, swag_from
from pathlib import Path
from db import init_app, get_db

#cria a aplicação flask (API)
app = Flask(__name__)

# criar pasta para salvar o banco de dados

Path(app.instance_path).mkdir(parents=True, exist_ok=True)

# colocar o nome desta pasta + arquivo de bd no config["DATABASE"]

app.config["DATABASE"] = str(Path(app.instance_path) / "chamados.sqlite")

# iniciar a aplicação registrando o banco de dados

init_app(app)

#cria a interface da documentação da API

swagger = Swagger(app, template={
    "swagger": "2.0", 
    "info": {
    "title": "API de chamados",
    "version": "0.1",
    "description": "Projeto da disciplina ADS0021"
}})

def validar_dados(dados, campos):
    if not isinstance(dados, dict):
        return "envie obj JSON"
    for campo in campos:
        valor = dados.get(campo, None)
        if not isinstance(valor, str) or not valor.strip():
            return f"O campo {campo} precisar ser preenchido"
    return None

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
    #obtem conteudo enviado via POST --> precisa importar o request
    dados = request.get_json(silent=True)

 # validar os dados
    erro = validar_dados(dados, ["titulo", "descricao", "solicitante", "prioridade"])
    if erro:
        return {"mensagem": erro}, 400
  
# salvar no banco de dados
    db = get_db()

    with db:
        cursor = db.execute(
            "INSERT INTO chamados (titulo, descricao, solicitante, prioridade)"
            " VALUES (?, ?, ?, ?)",
            (dados["titulo"].strip(), 
             dados["descricao"].strip(),
             dados["solicitante"].strip(),
             dados["prioridade"].strip())
        )
    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (cursor.lastrowid,)).fetchone()
    return {
        "message": "Chamado criado",
        "chamado": dict(chamado)
    }, 201

@app.get('/chamados')
@swag_from('docs_rotas/read_chamados.yml')
def read_chamados():
    db = get_db()
    chamados = db.execute("SELECT * FROM chamados ORDER BY id").fetchall()
    return [dict(chamado) for chamado in chamados], 200
        

@app.get('/chamados/<int:chamado_id>')
@swag_from('docs_rotas/read_chamado_by_id.yml')
def read_chamado_by_id(chamado_id):
    db = get_db()
    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (chamado_id,)).fetchone()
    if chamado is None:
        return {"mensagem": "Chamado não encontrado"}, 404
    return dict(chamado), 200


@app.put('/chamados/<int:chamado_id>')
@swag_from('docs_rotas/update_chamado.yml')
def update_chamado(chamado_id):
    db = get_db()
    #Localizar o chamado que o usuario quer editar
    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (chamado_id,)).fetchone()
    if chamado is None:
        return {"message": "Chamado não encontrado"}, 404  
    #obtem os dados do cliente
    dados = request.get_json(silent=True)
    # validar dados
    erro = validar_dados(dados, ["titulo", "descricao", "solicitante", "prioridade", "status"])
    if erro:
            return {"message": erro}, 400

    #atualiza banco

    with db:
        db.execute("UPDATE chamados "
                   "SET titulo = ?, descricao = ?, solicitante = ?, prioridade = ?, status = ? "
                   "WHERE id = ?",
                   (
                    dados["titulo"].strip(), 
                    dados["descricao"].strip(), 
                    dados["solicitante"].strip(), 
                    dados["prioridade"].strip(),
                    dados["status"].strip(),
                    chamado_id,
                   ),
                )
    #localiza chamado atualizado para devolver na resposta
    atualizado = db.execute("SELECT * FROM chamados WHERE id = ?", (chamado_id,)).fetchone()        
    #retorna o chamado atualizado
    return {
        "message": "Chamado editado",
        "chamado": dict(atualizado)
    }, 200   


@app.delete('/chamados/<int:chamado_id>')
@swag_from('docs_rotas/delete_chamado.yml')
def delete_chamado(chamado_id):
    #Localizar o chamado a ser deletado
    db = get_db()
        #verifica se o chamado existe
    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (chamado_id,)).fetchone()
    if chamado is None:
        return {"message": "Chamado não encontrado"}, 404
    
    #Excluir chamado da lista
    with db:
        db.execute("DELETE FROM chamados WHERE id = ?", (chamado_id,))
    return '', 204

if __name__ == '__main__':
    app.run(debug=True)