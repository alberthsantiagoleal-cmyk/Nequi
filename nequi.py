def menu():
    print("""*** NEQUI ***
1. Cargar saldo
2. Pagar
3. Transferir dinero
4. Mostrar saldo
5. Salir
--------
Opción (1-5)? """)
    

def leer_opcion():
    op = input()
    while not op.isdigit() or int(op) < 1 or int(op) > 5:
        print("Error. Opción inválida. Digite un número de 1 a 5.")
        input("Presione cualquier tecla para continuar")
        print("\n\n")
        menu()
        op = input()
    return int(op)


def cargar_saldo(saldo):
    try:
        monto = int(input("Ingresar saldo a cargar: "))
        if monto > 0:
            saldo += monto
            print("Monto válido, su saldo es", saldo)
        else:
            print("Error. Monto inválido")
    except ValueError:
        print("Error. No es un monto válido")
    return saldo


def pagar(saldo):
    try:
        pago = int(input("Ingresar valor del pago: "))
        if pago > 0 and pago <= saldo:
            saldo -= pago
            print("Su pago se realizó con éxito. Saldo restante:", saldo)
        elif pago > saldo:
            print("Fondos insuficientes")
        else:
            print("Monto inválido")
    except ValueError:
        print("Error. Pago inválido")
    return saldo


def transferir_dinero(saldo):
    try:
        num = input("Ingresar número de teléfono: ")
        if not num.isdigit() or len(num) != 10:
            print("Número de teléfono inválido")
            return saldo

        transferencia = int(input("Ingresar valor a transferir: "))
        if transferencia > 0 and transferencia <= saldo:
            saldo -= transferencia
            print("Número destinatario:", num)
            print("Transferencia confirmada. Su saldo es", saldo)
        elif transferencia > saldo:
            print("Saldo insuficiente")
        else:
            print("Monto inválido")
    except ValueError:
        print("Error. Transferencia inválida")
    return saldo


def main():
    opcion = 0
    saldo = 0

    while opcion != 5:
        menu()
        opcion = leer_opcion()

        if opcion == 1:
            saldo = cargar_saldo(saldo)
        elif opcion == 2:
            saldo = pagar(saldo)
        elif opcion == 3:
            saldo = transferir_dinero(saldo)
        elif opcion == 4:
            print("Su saldo es", saldo)
        elif opcion == 5:
            print("\nGracias por usar el software. ADIOS.")

        input("Presione cualquier tecla para continuar....")
        print("\n\n")


main()