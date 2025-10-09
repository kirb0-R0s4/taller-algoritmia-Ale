nombre=input("¿cual es tu nombre?")
print("hola"+nombre+" vamos a hacer una suma")
num_uno=int(input("porfavor escribe el primer valor"))
num_dos=int(input("porfavor escribe el segundo valor"))
resultado=num_uno+num_dos
print(nombre+" el resultado de la suma es:",resultado)
print("perfecto!"+nombre+" ahora realizaremos una cuadratica")
num_tres=int(input("porfavor escribe el tercer valor"))
resultado1=num_tres*num_tres
print(nombre+" el resultado de la cuadratica es:",resultado1)
print("perfecto!"+nombre+" ahora realizaremos una resta")
num_four=int(input("porfavor escribe el cuarto valor"))
num_five=int(input("porfavor escribe el quinto valor"))
resultado2=num_four-num_five
print(nombre+" el resultado de la  resta es:",resultado2)
print("perfecto!"+nombre+" ahora realizaremos una multiplicacion")
num_six=float(input("porfavor escribe el sexto valor"))
num_seven=float(input("porfavor escribe el septimo valor"))
resultado3=num_six*num_seven
print(nombre+" el resultado de la  multiplicacion es:",resultado3)
print("perfecto!"+nombre+" ahora realizaremos una division")
num_eight=float(input("porfavor escribe el octavo valor"))
num_nine=int(input("porfavor escribe el noveno valor"))
resultado4=num_eight/num_nine
print(nombre+" el resultado de la division es:",resultado4)
print("perfecto!"+nombre+" ahora realizaremos un porcentaje")
porc=float(input("ingrese el porcentaje"))
valor=float(input("por favor escriba el equivalente al"+"por ciento"))
resultado5=valor*100/porc
print("si,", porc, "por ciento es",valor, "entonces el resultado es",resultado5)