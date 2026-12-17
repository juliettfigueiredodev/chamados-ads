# ENTREGA 03
# Operação: Listar sem registros (GET /chamados)
![alt text](assets/passo1.png)

# Operação: Cadastrar dois chamados diferentes (POST /chamados)
    {
        "descricao": "não liga",
        "prioridade": "alta",
        "solicitante": "alecrim",
        "titulo": "impressora quebradaa"
    }
![Cadastro chamado 1](assets/cadastro1.png)
    {
        "descricao": " monitor não liga",
        "prioridade": "media",
        "solicitante": "joaquina",
        "titulo": "desktop quebrado"
    }
![Cadastro chamado 2](assets/cadastro2.png)

# Operação: Listar os chamados (GET /chamados)

![chamados registrados](assets/chamadosregistrados.png)

# Operação: Consulta por ID (GET /chamados/{chamado_id})

 ![consulta 1](assets/consulta1.png)
 ![consulta 2](assets/consulta2.png)

# Operação: Editar chamado por ID (PUT /chamados/{chamado_id})

{
  "descricao": "não conecta na rede",
  "prioridade": "media",
  "solicitante": "Joao",
  "status": "em andamento",
  "titulo": "impressora sem acesso"
}

![Chamado editado](assets/chamadoeditado.png)

# Operação: Nova consulta a lista (GET /chamados)

![Segunda consulta](assets/segundaconsulta.png)

# Operação: Excluir o primeiro cadastro (DELETE /chamados/{chamado_id})

![Chamado 1 excluido](assets/chamadoexcluido.png)

# Operação: Consulta ao chamado excluído (GET /chamados/{chamado_id})

![Consulta ao chamado excluído](assets/Consultachamadoexcluido.png)

# Operação: Consulta a lista com apenas o segundo chamado

![Lista com apenas o segundo chamado](assets/Listacomapenasosegundochamado.png)

# Operação: Atualizar e excluir o ID inexistente

![Tentanto atualizar ID inexistente](assets/TentandoatualizarIDinexistente.png)

![Tentando excluir](assets/TentandoexcluirIDinexistente.png)

# ENTREGA 04
# PERSISTÊNCIA

# Cadastre um chamado, reinicie a API e consulte o registro.
![CADASTRO DE CHAMADO](assets/CADASTROCHAMADO.png)
![CONSULTA DE REGISTRO](assets/CONSULTAREGISTRO.png)

# Atualize esse chamado, reinicie a API e confira os novos dados.
![ATUALIZADO](assets/ATUALIZADO.png)
![NOVOSDADOS](assets/NOVOSDADOS.png)

# Exclua o chamado, reinicie a API e confirme que a consulta retorna 404.
![EXCLUSAO](assets/EXCLUSAO.png)
![CONSULTARETORNA404](assets/CONSULTARETORNA404.png)

# Confira que atualizar ou excluir um chamado não modifica os demais.
![ANTES](assets/image.png)
![DEPOIS](assets/image-1.png)

# Teste consulta, atualização e exclusão de IDs inexistentes.
![CONSULTA_ID_INEX](assets/CONSULTA_ID_INEX.png)
![ATUALIZA_ID_INEX](assets/ATUALIZA_ID_INEX.png)
![EXCLUI_ID_INEX](assets/EXCLUI_ID_INEX.png)
