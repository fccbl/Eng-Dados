import sqlite3


class Load:
    """Classe para carregar dados de universidades em um banco SQLite."""

    def __init__(self):
        """Inicializa a classe Load."""
        pass

    def create_sqlite_table(self, universities_list, db_name, table_name):
        """Cria uma tabela SQLite e insere a lista de universidades fornecida."""

        # Criar o banco e se concectar nele
        con = sqlite3.connect(f"{db_name}.db")
        c = con.cursor()
        # Criar a tabela caso não exista
        c.execute(
            f"""
        CREATE TABLE IF NOT EXISTS {table_name}
                (
                id INTERGER PRIMARY KEY,
                name TEXT,
                country TEXT,
                state_province TEXT,
                web_pages TEXT,
                domains TEXT
                );
        """
        )
        # Inserir cada universidade da lista na tabela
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
