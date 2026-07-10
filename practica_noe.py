
tareas = []

def validacion_descripcion(descripcion):
    if descripcion.strip() == "":
        return False
    else:
        return True
def validacion_prioridad(prioridad):
    if prioridad < 1 or prioridad > 10:
        return False
    else:
        return True
def validacion_tiempo_estimado (tiempo_estimado):
    if tiempo_estimado <= 0:
        return False
    else:
        return True
def agregar_tarea (lista_tarea):
    descripcion = input ("Ingrese descripcion: ")
    while True:
        try:
            prioridad = int (input("Ingrese la prioridad, esta debe ser entre 1 y 10: "))
        except ValueError:
            print ("Solo debe ingresar numeros enteros")
            continue
        break
    while True:
        try:
            tiempo_estimado = float (input ("Ingrese tiempo estimado: "))
        except ValueError:
            print ("Solo debe ingresar numeros enteros o numeros decimales")
            continue
        break

    if (validacion_descripcion(descripcion) and validacion_prioridad (prioridad) and validacion_tiempo_estimado (tiempo_estimado)) == False:
        return print ("La tarea no se pudo registrar debido a que tienes errores")
    else:
        tarea_nueva = lista_tarea.append({"descripcion":descripcion,"prioridad":prioridad,"tiempo_estimado":tiempo_estimado,"completada":False})
        return tarea_nueva
def buscar_tarea (lista_tareas,descripcion_a_buscar):
    posicion = -1
    for diccionario_tarea in lista_tareas:
        if diccionario_tarea ["descripcion"] == descripcion_a_buscar:
            posicion = lista_tareas.index(diccionario_tarea)
    return posicion
def actualizar_estado (lista_tareas):
    for diccionario_tarea in lista_tareas:
        if diccionario_tarea ["prioridad"] >= 5 :
            diccionario_tarea ["completada"] = True
    
def menú ():
    print ("========== MENÚ PRINCIPAL ==========")
    print ("1. Agregar tarea")
    print ("2. Buscar tarea")
    print ("3. Eliminar tarea")
    print ("4. Actualizar estado")
    print ("5. Mostrar tareas")
    print ("6. Salir")
    print ("=====================================")
def opcion ():
    while True:
        try:
            opcion= int (input("Ingrese una opcion del menú:"))
        except ValueError:
            print ("Solo debe ingresar numeros enteros")
            continue
        break
    return opcion

while True:
    menú()
    match opcion ():
        case 1:
            print ("Ha ingresado a agregar tarea")
            agregar_tarea (tareas)
        case 2:
            print ("Ha ingresado buscar tarea por descripción")
            while True:
                descripcion_buscar= input ("Ingrese la descripcion de la tarea que desa buscar:")
                if validacion_descripcion (descripcion_buscar) == False:
                    print ("La descripcion a buscar no puede ser vacia o tener solo espacios")
                else:
                    break
            if buscar_tarea (tareas,descripcion_buscar) == -1:
                print ("Tarea no encontrada")
            else:
                print (tareas [buscar_tarea (tareas,descripcion_buscar)])

        case 3:
            print ("Ha ingresado a eliminar tarea")
            while True:
                descripcion_eliminar= input ("Ingrese la descripcion de la tarea que desa eliminar:")
                if validacion_descripcion (descripcion_eliminar) == False:
                    print ("La descripcion a eliminar no puede ser vacia o tener solo espacios")
                else:
                    break
            
            if buscar_tarea (tareas,descripcion_eliminar) == -1:
                print ("No se pudo eliminar la tarea por que no se encontro la descripción")
            else:
                tareas.remove(tareas [buscar_tarea (tareas,descripcion_buscar)])
                print ("Su tarea se ha eliminado con exito")
                print (tareas)
        case 4:
            print ("Ha ingresado a actualizar estado de tareas")
            actualizar_estado (tareas)
            print ("Se han actualizado las tareas")
            print (tareas)
        case 5:
            print ("Ha ingresado a ver tareas")
            actualizar_estado (tareas)
            print ("=== LISTA DE TAREAS ===")
            for datos_tareas in tareas:
                print ("Descripción:",datos_tareas["descripcion"])
                print ("Prioridad:",datos_tareas["prioridad"]) 
                print ("Tiempo estimado:",datos_tareas["tiempo_estimado"])
                if datos_tareas["completada"] == True:
                    print ("Estado: COMPLETADA") 
                else:
                    print("Estado: PENDIENTE")
                print ("********************************************")
            
        case 6:
            print ("Gracias por usar el sistema. Vuelva Pronto")
            break
        case _:
            print ("Debes ingresar una opción valida.")