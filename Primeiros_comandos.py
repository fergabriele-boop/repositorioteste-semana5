"""
Sistema de Vendas - Primeiros Comandos em Python

Este arquivo é um guia introdutório aos comandos básicos do Python,
comparando com o Portugol. Vamos aprender de forma simples e passo a passo!
"""

# ===========================================
# 1. TIPOS DE DADOS EM PYTHON
# ===========================================
# Em Python, trabalhamos com diferentes tipos de dados, assim como no Portugol:
# - int: para números inteiros (ex: 10, -5, 0) → Equivalente ao "inteiro" no Portugol
# - float: para números decimais (ex: 10.5, -3.14) → Equivalente ao "real" no Portugol
# - str: para textos (ex: "Olá", "Python") → Equivalente ao "caractere" ou "cadeia" no Portugol
# - bool: para valores verdadeiro/falso (True ou False) → Equivalente ao "lógico" no Portugol

# Exemplos práticos:
numero_inteiro = 25          # int
numero_decimal = 19.99       # float
texto = "Sistema de Vendas"   # str
ativo = True                 # bool

print("=== Exemplos de Tipos de Dados ===")
print(f"Número inteiro: {numero_inteiro}")
print(f"Número decimal: {numero_decimal}")
print(f"Texto: {texto}")
print(f"Ativo: {ativo}")
print()  
# Linha em branco para separar

# ===========================================
# 2. ENTRADA DE DADOS
# ===========================================
# Para receber informações do usuário, usamos a função input().
# Ela sempre retorna uma string (texto), mesmo que o usuário digite um número.
# Se quisermos um número, precisamos "converter" usando int() para inteiro ou float() para decimal.

print("=== Entrada de Dados ===")
idade = int(input("Digite sua idade (apenas números): "))  # Converte para inteiro
preco = float(input("Digite o preço do produto (use ponto para decimal): "))  # Converte para float

print(f"Você digitou idade: {idade} anos")
print(f"Você digitou preço: R$ {preco:.2f}")  # :.2f formata com 2 casas decimais
print()

# ===========================================
# 3. SAÍDA DE DADOS (PRINT)
# ===========================================
# O comando print() mostra informações na tela.
# Podemos mostrar texto direto, valores de variáveis, ou misturar tudo.

print("=== Saída de Dados ===")
print("Olá, seja bem-vindo ao Sistema de Vendas!")  # Texto direto
print("A idade digitada foi:", idade)  # Texto + variável
print(f"O preço digitado foi: R$ {preco:.2f}")  # Usando f-string para formatar
print()

# ===========================================
# 4. OPERADORES MATEMÁTICOS
# ===========================================
# Python usa os mesmos símbolos matemáticos que conhecemos:
# + : adição (soma)
# - : subtração
# * : multiplicação
# / : divisão

print("=== Operadores Matemáticos ===")
a = 10
b = 5

soma = a + b
subtracao = a - b
multiplicacao = a * b
divisao = a / b

print(f"{a} + {b} = {soma}")
print(f"{a} - {b} = {subtracao}")
print(f"{a} * {b} = {multiplicacao}")
print(f"{a} / {b} = {divisao}")
print()

# ===========================================
# 5. CONDIÇÕES (IF, ELIF, ELSE)
# ===========================================
# As condições permitem que o programa tome decisões baseado em situações.
# - if: "se" uma condição for verdadeira, execute este bloco
# - elif: "senão se" (verifica outra condição se a primeira foi falsa)
# - else: "senão" (executa se nenhuma condição anterior foi verdadeira)

print("=== Condições ===")
# Exemplo 1: Verificando idade
idade_teste = 18

if idade_teste >= 18:
    print("✅ Você é maior de idade!")
elif idade_teste >= 13:
    print("🟡 Você é adolescente!")
else:
    print("❌ Você é menor de idade!")

# Exemplo 2: Verificando preço
preco_teste = preco  # Usando o preço que o usuário digitou

if preco_teste > 100:
    print("💰 Produto caro! Ofereça desconto.")
elif preco_teste > 50:
    print("💵 Produto de preço médio.")
else:
    print("🤑 Produto barato! Ótima oportunidade.")

print()
print("=== Fim do Tutorial ===")
print("Agora você conhece os comandos básicos do Python!")
print("Pratique executando este código e modificando os valores.")

