def gerar_relatorio():
    vendas = []

    with open("vendas.txt", "r") as arquivo:
        for linha in arquivo:
            vendas.append(float(linha.strip()))

    total = sum(vendas)

    with open("relatorio.txt", "w") as rel:
        rel.write("RELATÓRIO DE VENDAS\n")
        rel.write(f"Total de vendas: {len(vendas)}\n")
        rel.write(f"Valor total: {total}\n")
