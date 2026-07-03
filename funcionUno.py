def vaidar_credenciales(numero_intentos, nombre_usuario, contraseña_usuario):
    contador=0
    usuario_bd="Mbappe"
    contraseña_bd="ganamos"
    while(contador<numero_intentos):
        
        if(nombre_usuario==usuario_bd and contraseña_usuario==contraseña_bd):
            print("Exceente papi 👍")
            return True
        else:
            print("Te equivocaste messi ❎")
            contador=contador+1
            return False
        

