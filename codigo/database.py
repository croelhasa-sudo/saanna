import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "banco_de_dados" / "delivery_express.db"


def conectar():
    return sqlite3.connect(DB_PATH)


def criar_tabela():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pedidos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente TEXT NOT NULL,
            pedido TEXT NOT NULL,
            valor REAL NOT NULL,
            status TEXT DEFAULT 'Pendente'
        )
    """)

    conexao.commit()
    conexao.close()


if __name__ == "__main__":
    criar_tabela()
    print("Banco de dados criado com sucesso!")