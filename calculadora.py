
def Suma (a ,b):
    return a+b

def Resta (a, b):
    return a-b

def Division(a, b):
    return a/b

def Multiplacacion(a, b):
    return a * b

a = int(input("Ingrese un numero"))
b = int(input("Ingrese otro núemro"))



print("0 suma")
print("1 resta")
print("2 multiplicacion")
print("3 division")

elecion =int(input("ingresa una opicio"))

if elecion == 0 :
    print(Suma(a, b))
elif elecion == 1 :
    print(Resta(a, b))
elif elecion == 2:
    print(Multiplacacion(a,b))
elif elecion == 3:
    print(Division(a,b))
else:
    print("Opcion no valida") 