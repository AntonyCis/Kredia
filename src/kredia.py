from pathlib import Path
from openpyxl import Workbook, load_workbook

#Ruta de archivo y encabezado
archivo = Path("docs/historialVentas.xlsx")
encabezados = ["Precio"]

# Inicializacion de openpyxl
if archivo.exists():
    wb = load_workbook(archivo)
    ws = wb.active
else:
    wb = Workbook()
    ws = wb.active
    ws.title = "Ventas"
    ws.append(encabezados)

#Lista general
lista_ventas = []

#Funciones del sistema
def menu():
    print("---- MENU KREDIA -----")
    print()
    print("1. Registrar ventas")
    print("2. Editar ventas")
    print("3. Historial de ventas")
    print("4. Salir")
    print()

menu()

def registroVentas(ventas):
    print("-- SISTEMA DE REGISTRO DE VENTAS --\n")
    ingreso = float(input("Ingrese el precio de la venta o ingrese 0 para salir: "))
    while ingreso > 0:
        ventas.append(ingreso)
        print(ventas)
        ingreso = float(input("Ingrese el precio de la venta o ingrese 0 para salir: \n"))
    for venta in ventas:
        ws.append([venta])
    #Guardar archivo
    wb.save(archivo)
    menu()
    return ventas



def edicionVentas(ventas):
    print("-- EDICION DE VENTAS -- ")


def historial(ventas):
    print("-- HISTORIAL DE VENTAS --")
    contador = 0
    for venta in ventas:
        contador += 1
        print(contador ,". ", venta)
    menu()


#Condicionales Menu
while True:
    seleccion = int(input("Escriba el numero al que desea ingresar: "))

    if(seleccion == 1):
        registroVentas(lista_ventas)
    elif(seleccion == 2):
        edicionVentas(lista_ventas)
    elif(seleccion == 3):
        historial(lista_ventas)
    elif(seleccion == 4):
        print("Gracias por usar Kredia!! Vuelve Pronto")
        break
    else:
        print("Seleccione un numero valido!!!")
        print()
        menu()

