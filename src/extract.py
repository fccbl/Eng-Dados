import requests
from typing import List, Dict, Any

class Extract:
    """Classe para extrair dados de universidades de um país."""

    def __init__(self) -> None:
        """Inicializa a classe Extract."""
        pass

    def extract_country(self, country: str) -> List[Dict[str, Any]]:
        """Retorna uma lista de universidades de um país específico."""

        # Monta a URL da API com o país
        url: str = f"http://universities.hipolabs.com/search?country={country}"

        # Faz a requisição HTTP GET
        response = requests.get(url)

        # Verifica se houve algum erro na requisição        
        response.raise_for_status()

        # Converte a resposta JSON em lista de dicionários
        universities: List[Dict[str, Any]] = response.json()
        
        # Retorna a lista de universidades
        return universities