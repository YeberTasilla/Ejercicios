def ingreso():
    while True:
        n = int(input("Ingrese el número de términos: "))
        print("O de dos cifras")
        if (n >= 1):
            return n
        else:
            print("Ingrese un número mayor o igual a 1")
            print("el numero que sea positivo")
    
def serie(n):
    lista = []
    
    if (n >= 1):
        lista.append(2)  
    if (n >= 2):
        lista.append(5)  
    
    for i in range(2, n):
        lista.append(lista[i-1] + lista[i-2])
    return lista
    

def salida(n):
    terminos = serie(n)
    print(f"\nLos {n} primeros términos de la serie son: ")
    print("Numeros: ")
    print(terminos)

# invocación de funciones 
n = ingreso()
salida(n)