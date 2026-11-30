def calcular_media(notas):
    """Calcula a média aritmética de uma lista de notas."""
    if not notas:
        raise ValueError("Informe pelo menos uma nota.")
    if any(not isinstance(n, (int, float)) for n in notas):
        raise TypeError("Todas as notas devem ser numéricas.")
    if any(n < 0 or n > 10 for n in notas):
        raise ValueError("As notas devem estar entre 0 e 10.")
    return sum(notas) / len(notas)


def obter_situacao(media):
    """Retorna a situação do aluno conforme a média."""
    if not isinstance(media, (int, float)):
        raise TypeError("A média deve ser numérica.")
    if media < 0 or media > 10:
        raise ValueError("A média deve estar entre 0 e 10.")
    return "Aprovado" if media >= 7 else "Reprovado"


if __name__ == "__main__":
    try:
        quantidade = int(input("Quantas notas deseja informar? "))
        notas = []
        for indice in range(quantidade):
            nota = float(input(f"Digite a {indice + 1}ª nota (0 a 10): "))
            notas.append(nota)

        media = calcular_media(notas)
        print(f"Média: {media:.2f}")
        print(f"Situação: {obter_situacao(media)}")
    except (ValueError, TypeError) as erro:
        print(f"Entrada inválida: {erro}")
