# 1. Entrada de dados
codigo_aluno = input("Digite o código do aluno: ")
idade = int(input("Digite a idade do aluno: "))
n1 = float(input("Digite a nota 1: "))
n2 = float(input("Digite a nota 2: "))
n3 = float(input("Digite a nota 3: "))

# 2. Cálculo da Média Ponderada
# Identifica a maior nota para aplicar peso 4, as outras recebem peso 3
notas = [n1, n2, n3]
maior_nota = max(notas)
notas.remove(maior_nota) # Remove a maior para sobrarem as outras duas

media = (maior_nota * 4 + notas[0] * 3 + notas[1] * 3) / 10

# 3. Classificação por Idade (Categorias)
if 5 <= idade <= 7:
    categoria = "Infantil A"
elif 8 <= idade <= 10:
    categoria = "Infantil B"
elif 11 <= idade <= 13:
    categoria = "Juvenil A"
elif 14 <= idade <= 17:
    categoria = "Juvenil B"
elif idade >= 18:
    categoria = "Adulto"
else:
    categoria = "Sem categoria (muito jovem)"

# 4. Verificação de Aprovação
status = "APROVADO" if media >= 5 else "REPROVADO"

# 5. Saída de Resultados
print("-" * 30)
print(f"Código do Aluno: {codigo_aluno}")
print(f"Categoria: {categoria}")
print(f"Notas: {n1}, {n2}, {n3}")
print(f"Média Final: {media:.2f}")
print(f"Status: {status}")
