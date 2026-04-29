import pyfiglet

titulo = pyfiglet.figlet_format("Alan")
print(titulo)
while True:
    frase = input("Introduce algo: ")
    if frase == "salir":
        break
    print(frase)