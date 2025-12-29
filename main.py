"""
Eu preciso de um programa que registre as vendas do dia.

Pergunta Inicial: O programa deve perguntar primeiro quantas vendas foram feitas no dia.

O Loop (for): Para cada venda, você deve pedir o valor do produto.

A Regra de Negócio (O detalhe do cliente): * Se a venda for acima de R$ 100,00, eu dou um desconto de 10% para o cliente.

Se for abaixo de R$ 100,00, o preço continua o mesmo.

O Histórico: No final, eu quero ver uma lista com todos os valores finais (já com os descontos aplicados) e o valor total que entrou no meu caixa.

O que eu vou avaliar quando você me entregar:
Se você conseguiu aplicar o desconto de 10% corretamente dentro do for.

Se a lista final mostra os valores já transformados.

A clareza das mensagens (afinal, meus funcionários que vão usar).
"""

nome = input('Digite seu nome: ')
print(f'Bem vindo {nome}!')
quantidade = int(input('Quantas vendas fez hoje?: '))
contador = []
resultado = 0
valorReal = []

for venda in range(1, quantidade + 1):
    produto = input('Digite Qual produto você vendeu: ')
    contador.append(produto)
    valor = float(input(f'Digite o preço do {venda}º produto: '))
    valorReal.append(valor)
    desconto = valor * 0.10
    if valor > 100:
        desconto = valor * 0.10
        resultado = valor + resultado - desconto

    else:
        resultado = valor + resultado

total_vendas = sum(valorReal)

print(f'{nome}, você vendeu hoje, {contador}, o valor total de vendas foi {valorReal} com a soma de {total_vendas}, com seu desconto de 10% acima de R$100 '
      f'você somou hoje, {resultado:.2f} de vendas!')
