nombre=input("bienvenidx a esta historia interactiva, ¿cual es tu nombre? ")
print("Bienvenido"+nombre+" quien va a ser el protagonista de esta historia?")
print("a) una niña")
print("b) un varon")
print("c) un perrito")
opcion=input("escribe el inciso que elegiste a continuacion: ")
if opcion=="a":
    print("perfecto, nuestra protagonista sera una niña. esta niña esta en su casa, pero tiene ganas de salir a la calle")
    salirm=input("¿deberia salir? ")
    if salirm=="si":
        print("perfecto! la pequeña sale de la casa y camina hasta la la calle, ahi hay dos caminos, uno a la izquierda y otro a la derecha")
        camino=input("cual deberia tomar la niña? ")
        if camino=="izquierda":
            print("la niña camina y camina, hasta llegar a un parque muy lindo, en el que hay muchos juegos, pasto fresco etc.")
            juegos=input("a que juego deberia subir? la resbaladilla, el columpio o el sube y baja? ")
            if juegos=="columpio":
                print("la niña se divertio mucho en el columpio! pero ahora quiere seguir con su exploracion")
            elif juegos=="resbaladilla":
                print("se divertio, pero se raspo un poco, lastimada decide continuar con su exploracion")
            elif juegos=="sube y baja":
                print("esta sola, no puede jugar ahi, molesta decide seguir con su camino")
            print("siguio por el camino de la izquierda, hasta que se encontro un camion de helados, ahi una persona le ofrece helado gratis")
            helado=input("quieres helado? ")
            if helado=="si":
                print("okay! el señor dijo que el helado estaba dentro del camion, y que no te lo podia dar por la ventanilla")
#aqui todavia puedes salvarte 
                camioneta=input("entramos?")
                if camioneta=="si":
                    input("el hombre te encierra en la camioneta y te secuestra, lo lamento, has perdido")
                    #si eliges no, puedes ir a lo de if helado y seguir jugando 
                if camioneta=="no":
                    print("el hombre parece molesto, te dice que esperes un segundo, sale de la camioneta y empieza  jalarte del brazo!! rapido niña! patealo o muerdelo!")
                    atacar=input("que haras?")
                if atacar=="morder":
                    print("lo muerdes lo mas fuerte que puedes, pero no lo consigues, te ha secuestrado, tu historia termina aqui")
                elif atacar=="patear":
                    print("lo pateas en la entrepierna y te suelta, corres lo mas rapido que puedes a tu casa, felicidades! has vencido")
            elif helado=="no":
                print("el hombre parece molesto, te dice que esperes un segundo, sale de la camioneta y empieza  jalarte del brazo!! rapido niña! patealo o muerdelo!")
                atacar=input("que haras?")
                if atacar=="morder":
                    print("lo muerdes lo mas fuerte que puedes, pero no lo consigues, te ha secuestrado, tu historia termina aqui")
                elif atacar=="patear":
                    print("lo pateas en la entrepierna y te suelta, corres lo mas rapido que puedes a tu casa, felicidades! has vencido")
        elif camino=="derecha":
            print("la niña camina hasta un callejon sin salida, decepcionada vuelve a casa, tu historia a terminado")
    elif salirm=="no":
        print("que aburrido eres, tu historia termina aqui")