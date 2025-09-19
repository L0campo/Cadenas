#ejemplo
# contar cuantas palabras tinene un texto que el usuario ingrese.

tex= input("ingrese un texto: ")
pos= tex. find(" ")
cont=0
while pos != -1:
    cont= cont+1
    pos= tex.find(" ", pos +1)

    print(f"la cantidad de palabras es : {cont+1}")

