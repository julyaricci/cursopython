evento = input("O que aconteceu hoje na missão? ")

with open("diario.txt", "a") as arquivo:
    arquivo.write(f"- {evento}\n")

print("Registrado no diário de bordo!")