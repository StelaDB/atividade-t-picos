from src.analisador import AnalisadorTexto

if __name__ == "__main__":
    analisador = AnalisadorTexto("textos/texto.txt")

    print("Palavras que começam com 'a':", analisador.palavras_comecam_com("a"))
    print("Palavras que contêm 'e':", analisador.palavras_contem_letra("e"))
    print("Texto com vírgulas substituídas:\n", analisador.substituir_virgulas())
    print("Datas encontradas:", analisador.extrair_datas())
    print("Texto com informações sensíveis ocultadas:\n", analisador.ocultar_infos_sensiveis())
    print(str(analisador))  # Usando dunder method __str__
    # Novas funcionalidades:
    print("Quantidade de palavras:", analisador.contar_palavras())
    print("Quantidade de linhas:", analisador.contar_linhas())
    print("Estatísticas do texto:", analisador.estatisticas())