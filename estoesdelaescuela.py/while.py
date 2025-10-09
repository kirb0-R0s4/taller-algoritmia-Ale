nombres=["Luis", "ale", "Carl"]
for nombre in nombres:
    if nombre=="Luis":
        print("bienvenido, luis.")
        print("escriba la contraseña")
        contraseña1=7509
        for contraseña in contraseña1:
            if contraseña==contraseña1:
                print("bienvenido al cajero")
ahorro=int(input("cual es su ahorro??"))
ejecutar=True
while ejecutar:
    print("opciones")
    print("presiona uno si deseas revisar tu saldo")
    print("presiona dos si deseas hacer un retiro")
    print("presiona tres si deseas hacer un abono")
    opcion=int(input("por favor selecciona la accion a realizar:"))
    if opcion==1:
        print("posees un saldo de ",ahorro," mxn")
        opcion_uno=input("deseas hacer otra operacion?")
        if opcion_uno=="si":
            print("perfecto, se le regresara al menu principal")
            ejecutar=True
        elif opcion_uno=="no":
            print("gracias por visitarnos, hasta luego")
            ejecutar=False
        else:
            print("lo lamentamos, esta no es una respuesta u opcion disponible")
    elif opcion==2:
        print("usted cuenta actualmente con un saldo de", ahorro)
        opcion_dos=int(input("escribe cuanto deseas retirar"))
        if opcion_dos>=ahorro:
            print("lo lamentamos, no cuenta con saldo suficiente para este retiro")
            resultado=ahorro-opcion_dos
