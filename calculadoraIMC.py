nombre=input("por favor escriba su nombre ")
print("bienvenido/a"+nombre+" el dia de hoy mediremos su IMC")

kg=float(input("escriba su peso aqui: "))
m=float(input("escriba su altura aqui: "))

imc=kg/(m*m)
print("su IMC es igual a", imc)

response=input("desea saber en que clasificacion se encuentra? ")
if response=="si":
    print("bien, a continuacion aparecera su clasificacion:")
    if imc<18.5:
        print("usted tiene peso bajo")
    elif imc>18.5:
        print("usted tiene un peso normal")
    elif imc>25:
            print("usted tiene sobre peso")
    else:
            print("usted tiene obesidad")
elif response=="no":
        print("nos vemos luego")