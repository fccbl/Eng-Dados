from src.extract import Extract
from src.load import Load
from typing import List, Dict, Any

# Instancia a classe Extract
ext: Extract = Extract()
# Instancia a classe Load
ld: Load = Load()

# Extrai universidades do Brasil da API
# O VS Code agora sabe que 'br' é uma List[Dict[str, Any]]
br: List[Dict[str, Any]] = ext.extract_country("Brazil")

# Cria tabela 'uni_br' e insere os dados extraídos do Brasil
ld.create_sqlite_table(br, "universidades", "uni_br")

# Extrai universidades da Itália da API
it: List[Dict[str, Any]] = ext.extract_country("Italy")

# Cria tabela 'uni_italy' e insere os dados extraídos da Itália
# Note: Sua função 'create_sqlite_table' retorna None, então não precisa atribuir a uma variável
ld.create_sqlite_table(it, "universidades", "uni_italy")
