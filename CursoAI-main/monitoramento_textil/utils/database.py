import sqlite3

def conectar():

    conexao = sqlite3.connect(
        "database/industria_textil.db"
    )

    return conexao