# 6 - Calculadora de Comissão

nome = input("Digite o nome do vendedor: ")
salario_fixo = float(input("Digite o salário fixo: "))
total_vendas = float(input("Digite o total de vendas: "))

comissao = total_vendas * 0.15
salario_final = salario_fixo + comissao

print("Vendedor:", nome)
print("Salário fixo: R$ %.2f" % salario_fixo)
print("Comissão: R$ %.2f" % comissao)
print("Total a receber: R$ %.2f" % salario_final)