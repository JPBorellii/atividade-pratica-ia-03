# 4 - Conversor de Temperatura

temp = float(input("Digite a temperatura: "))
origem = input("Digite a unidade de origem (C/F/K): ").upper()
destino = input("Digite a unidade de destino (C/F/K): ").upper()

resultado = temp

# Converte primeiro para Celsius
if origem == "F":
    resultado = (temp - 32) * 5/9
elif origem == "K":
    resultado = temp - 273.15

# Agora converte de Celsius para destino
if destino == "F":
    resultado = (resultado * 9/5) + 32
elif destino == "K":
    resultado = resultado + 273.15

print("Temperatura convertida:", round(resultado, 2), destino)