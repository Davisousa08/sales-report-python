from storage import salvar_vendas

def registrar_vendas():
    vendas = []

    while True:
        entrada = input("Digite o valor da venda (ou 'finalizar'): ")

        if entrada.lower() == "finalizar":
            break

        try:
            vendas.append(float(entrada))
        except ValueError:
            print("Valor inválido.")

    salvar_vendas(vendas)
    print("Total do dia:", sum(vendas))
