import sqlite3
from typing import List, Dict, Any

class Load:
    """Classe para carregar dados de universidades em um banco SQLite."""

    def __init__(self) -> None:
        """Inicializa a classe Load."""
        pass

    def create_sqlite_table(self, universities_list: List[Dict[str, Any]], db_name: str, table_name: str) -> None:
        """Cria uma tabela SQLite e insere a lista de universidades fornecida."""

        # Criar o banco e se concectar nele
        con: sqlite3.Connection = sqlite3.connect(f"{db_name}.db")
        c: sqlite3.Cursor = con.cursor()
        
        # Criar a tabela caso não exista
        c.execute(
            f"""
        CREATE TABLE IF NOT EXISTS {table_name}
                (
                id INTEGER PRIMARY KEY,
                name TEXT,
                country TEXT,
                state_province TEXT,
                web_pages TEXT,
                domains TEXT
                );
        """
        )
        
        # Inserir cada universidade da lista na tabela
        university: Dict[str, Any]
        for university in universities_list:
            c.execute(
                f"""INSERT INTO {table_name} (name, country, state_province, web_pages, domains) VALUES (?,?,?,?,?);""",
                (
                    university.get("name"),
                    university.get("country"),
                    university.get("state-province"),
                    ", ".join(university.get("web_pages", [])),
                    ", ".join(university.get("domains", [])),
                ),
            )
            
        # Salvar mudanças e fechar conexão
        con.commit()
        con.close()