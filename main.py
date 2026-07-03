from funcionUno import vaidar_credenciales
from funcionDos import crear_paciente
from funcionTres import clasificar_costo

print("🆗 Bienvenido a Michin sanito")
print("*******************")

nombres=input("Digita tu nombre")
contraseña=input("Digita tu contraseña: ")
resultado=aidar_credenciales(3,nombre,contraseña)

if(resultado==True):
    id=int(input("Digita el id: "))
    nombre=input("Digita el nombre: ")
    raza=input("Digita la raza: ")
    edad=int(input("Digita la edad: "))
    diagnostico=input("digita el diagnostico: ")
    costo_servicio=int(input("Digita eñl costo del servicio: "))

paciente=crear_paciente(id,nombres,raza,edad,diagnostico,costo_servicio)

clasificacion=clasificar_costo(costo_servicio)
print(f"Tu costo fue de {costo_servicio} y es considerado como {clasificacion}")
