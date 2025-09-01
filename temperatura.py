def temperaturas():
    print("\n===ingresa temperatura===")
    print("1.celsius a fahrenheit")
    print("2.celsius a kelvin")
    print("3.fahrenheit a celsius")
    print("4.fahrenheit a kelvin")
    print("5.kelvin a celsius")
    print("6.kelvin a fahrenheit")
    print("7.salir")

def cAf():
    numero = float(input("\ningrese temperatura: "))
    resul = (numero * 9/5) + 32
    print(f"la conversion de {numero}celsius a fahrenheit es {resul}f")

def cAk():
    numero = float(input("\ningrese temperatura: "))
    resul = numero + 273.15 
    print(f"la conversion de {numero}celsius a kelvin es {resul}k")

def main():
    while True:
        temperaturas()
        opcion = input("selecione conversion (1-7)")
        
        if opcion == '1':
            cAf()
        elif opcion == '2':
            cAk()
        elif opcion =='7':
            break

if __name__ == "__main__":
    main()
