def calcular_total(secoes, formulario, prazo):
    total = secoes * 80
    if formulario == "sim":
        total = total + 150
    if prazo < 7:
        total = total * 1.3
    return total

def gerar_mensagem(nome, total):
    return f"Olá, {nome}! Segue seu orçamento:\nLanding page: {formatar_reais(total)}\nObrigado por escolher nossos serviços!"

def formatar_reais(valor):
    return f"R$ {valor:.2f}".replace(".", ",")


nome_cliente = input("Nome do cliente: ")
secoes = int(input("Quantas seções a página vai ter? "))
prazo_entrega = int(input("Qual o prazo de entrega em dias? "))

formulario = input("Precisa preencher formulário? (sim/não) ").lower()

total = calcular_total(secoes, formulario, prazo_entrega)

mensagem = gerar_mensagem(nome_cliente, total)
print(mensagem)