número= int(input("Número: "))
binario = ""

while número > 0:
    residuo = número % 2
    binario = str(residuo) + binario 
    número = número // 2

print("Binario:", binario)
