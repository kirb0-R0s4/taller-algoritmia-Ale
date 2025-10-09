nombre=input("escriba su nombre por favor")
print("bienvenido/a"+nombre+" por favor escriba sus calificaciones de las siguientes materias:")
mate=float(input("matematicas:"))
quimica=float(input("quimica:"))
esp=float(input("español y comunicacion:"))
ingles=float(input("ingles:"))
tutoreo=float(input("yo y los demas:"))
historia=float(input("perspectivas del mundo actual:"))
computacion=float(input("pensamiento logico computacional"))

calif= mate+esp+quimica+ingles+tutoreo+historia+computacion/7
if calif == 100:
    print("excelente")
elif calif>90:
    print("bien")
elif calif>=80:
    print("regular")
elif calif>=70:
     print("bien, pero puedes hacerlo mejor!")
else:
    print("reprobado")