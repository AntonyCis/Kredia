print("---- MENU KREDIA -----")
print()

#Funciones del sistema
def menu():
    print("1. Registrar Facturas")
    print("2. Editar Facturas")
    print("3. Historial de Facturas")
    print("4. Salir")
    print()

menu()

def registroFacturas():
    print("-- SISTEMA DE REGISTRO DE FACTURAS --")

def edicionFacturas():
    print("-- EDICION DE FACTURAS -- ")

def historial():
    print("-- HISTORIAL DE FACTURAS --")


#Condicionales Menu
while True:
    seleccion = int(input("Escriba el numero al que desea ingresar: "))

    if(seleccion == 1):
        registroFacturas()
    elif(seleccion == 2):
        edicionFacturas()
    elif(seleccion == 3):
        historial()
    elif(seleccion == 4):
        print("Gracias por usar Kredia!! Vuelve Pronto")
        break
    else:
        print("Seleccione un numero valido!!!")
        print()
        menu()

