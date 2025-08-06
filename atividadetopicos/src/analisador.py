import re
from typing import List

class AnalisadorTexto:
    """
    Classe para análise de textos, incluindo busca de palavras, extração de datas,
    ocultação de informações sensíveis e estatísticas básicas.
    """
    def __init__(self, caminho_arquivo: str):
        """
        Inicializa o analisador lendo o texto do arquivo.
        :param caminho_arquivo: Caminho para o arquivo de texto.
        """
        self.caminho_arquivo: str = caminho_arquivo
        self.texto: str = self._ler_arquivo()

    def _ler_arquivo(self) -> str:
        """
        Lê o conteúdo do arquivo e retorna como string.
        """
        with open(self.caminho_arquivo, 'r', encoding='utf-8') as f:
            return f.read()

    def palavras_comecam_com(self, letra: str) -> List[str]:
        """
        Retorna lista de palavras que começam com a letra especificada.
        :param letra: Letra inicial.
        """
        return re.findall(rf'\b{letra}\w*', self.texto, re.IGNORECASE)

    def palavras_contem_letra(self, letra: str) -> List[str]:
        """
        Retorna lista de palavras que contêm a letra especificada.
        :param letra: Letra a ser buscada.
        """
        return re.findall(rf'\b\w*{letra}\w*\b', self.texto, re.IGNORECASE)

    def substituir_virgulas(self) -> str:
        """
        Substitui todas as vírgulas por pontos no texto.
        """
        return self.texto.replace(',', '.')

    def extrair_datas(self) -> List[str]:
        """
        Extrai datas nos formatos DD/MM/YYYY, D/M/YY, YYYY-MM-DD do texto.
        """
        datas = re.findall(r'\b\d{1,2}/\d{1,2}/\d{2,4}\b', self.texto)
        datas += re.findall(r'\b\d{4}-\d{2}-\d{2}\b', self.texto)
        return datas

    def ocultar_infos_sensiveis(self) -> str:
        """
        Oculta e-mails, CPFs e telefones do texto.
        """
        texto = re.sub(r'\b[\w\.-]+@[\w\.-]+\.\w{2,4}\b', '[EMAIL OCULTO]', self.texto)
        texto = re.sub(r'\b\d{3}\.\d{3}\.\d{3}-\d{2}\b', '[CPF OCULTO]', texto)
        texto = re.sub(r'\b(\(?\d{2}\)?\s?\d{4,5}-\d{4})\b', '[TELEFONE OCULTO]', texto)
        return texto

    def contar_palavras(self) -> int:
        """
        Conta o número de palavras no texto.
        """
        return len(re.findall(r'\b\w+\b', self.texto))

    def contar_linhas(self) -> int:
        """
        Conta o número de linhas no texto.
        """
        return len(self.texto.splitlines())

    def estatisticas(self) -> dict:
        """
        Retorna estatísticas básicas do texto.
        """
        return {
            "palavras": self.contar_palavras(),
            "linhas": self.contar_linhas(),
            "caracteres": len(self.texto)
        }

    def __str__(self) -> str:
        """
        Retorna uma representação resumida do analisador.
        """
        return f"Analisador de texto do arquivo: {self.caminho_arquivo}"