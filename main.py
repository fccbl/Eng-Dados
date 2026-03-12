from src.extract import Extract
from src.load import Load

# Instancia a classe Extract
ext = Extract()
# Instancia a classe Load
ld = Load()

# Extrai universidades do Brasil da API
br = ext.extract_country("Brazil")
# Cria tabela 'uni_br' e insere os dados extraídos do Brasil
ld.create_sqlite_table(br,"universidades","uni_br")

# Extrai universidades do Itália da API
it = ext.extract_country("Italy")
# Cria tabela 'uni_italy' e insere os dados extraídos da Itália
italy = ld.create_sqlite_table(it, "universidades", "uni_italy")
