# chamados-ads
projeto de API REST da disciplina de Programação para Web

## Estudante: Juliett de Medeiros Correia Figueirêdo
#### Objetivo do projeto: Criar a estrutura inicial da API de chamados de suporte, reproduzindo o desenvolvimento apresentado na videoaula “Criando a primeira API com Flask”.
## Como instalar as dependências:
    Abra o terminal na pasta do projeto e digite uv sync --locked
## Como executar a aplicação: 
    Digite uv run flask run
## Como inicializar o bd:
    Digite uv run flask --app app init-db
## Como acessar a rota inicial e qual resposta esperar:
    Acesse a rota inicial por: http://127.0.0.1:5000
    Resposta esperada:
   ![alt text](src/assets/rotainicial.png)

## Encontre a documentação:
    Inicie o servidor e depois acesse http://127.0.0.1:5000/apidocs/

## Endpoints:
    GET /
    GET /chamados
    POST /chamados
    GET /chamados/{chamado_id}
    PUT /chamados/{chamado_id}
    DELETE /chamados/{chamado_id}

## Exemplo de JSON para cadastro e atualização

{
  "descricao": "monitor não liga",
  "prioridade": "media",
  "solicitante": "Joaquina",
  "titulo": "desktop quebrado"
}







