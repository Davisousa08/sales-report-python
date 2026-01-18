from datetime import date

def salvar_vendas(vendas):
    hoje = date.today().isoformat()
    nome_arquivo = f"vendas_{hoje}.txt"

    total = sum(vendas)

    with open(nome_arquivo, "w") as arquivo:
        for valor in vendas:
            arquivo.write(f"{valor}\n")

        arquivo.write("\n")
        arquivo.write(f"TOTAL DO DIA: {total}\n")
