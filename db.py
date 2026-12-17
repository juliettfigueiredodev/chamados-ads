import sqlite3
from pathlib import Path

import click
from flask import current_app, g
from flask.cli import with_appcontext

# abrir conexão
def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row # tratamento para o sqlite retornar dicionários
    return g.db
# fechar conexão
def close_db(error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()

# executar DDLs
@click.command("init-db")
@with_appcontext
def init_db_command():
    schema = Path(__file__).with_name("schema.sql").read_text()
    
    #conecta ao db
    db = get_db()

    #executa o conteúdo do schema.sql
    db.executescript(schema)
    db.commit()

def init_app(app):
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command) # para poder iniciar o banco de dados pelo CLI
