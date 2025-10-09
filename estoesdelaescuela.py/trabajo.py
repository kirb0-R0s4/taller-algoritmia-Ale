while True:
    print("""indique la operacion a realizar
    
    1) sumar 
    2) restar
    3) multiplicar 
    4) dividir 
    5) salir de la calculadora""")
    eleccion=int(input())
    if eleccion==1:
        num_1=float(input("escriba el valor"))
        num_2=float(input("escriba el valor"))
        resultado=num_1+num_2
        print("su resultado es:",resultado)
    elif eleccion==2:
        num_3=float(input("escriba el valor"))
        num_4=float(input("escriba el valor"))
        resultado1=num_3-num_4
        print("su resultado es:",resultado1)    
    elif eleccion==3:
        num_5=float(input("escriba el valor"))
        numb_6=float(input("escriba el valor"))
        resultado2=num_5*numb_6
        print("su resultado es:",resultado2)
    elif eleccion==4:
        num_7=float(input("escriba el valor"))
        num_8=float(input("escriba el valor"))
        resultado3=num_7/num_8
        print("su resultado es:",resultado3)
    elif eleccion==5:
        print("okay! nos vemos luego")