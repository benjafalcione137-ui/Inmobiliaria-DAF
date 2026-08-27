tipo_propiedad = input("Ingrese el tipo de propiedad (casa, departamento, terreno): ")
direccion = input("Ingrese la dirección de la propiedad: ")
decision = input("Ingrese la decisión del propietario (vender, alquilar): ")
if decision.lower() == "alquilar": 
    precio = float(input("Ingrese el precio de alquiler: "))
    duracion = input("Ingrese la duración del contrato de alquiler (en meses): ")
    actualizacion = input("Ingrese cada cuantos meses se actualiza el precio del alquiler: ")
    indice_actualizacion = input("Ingrese el índice de actualización del precio del alquiler (IPC o ICL): ")
    if indice_actualizacion.lower() == "ipc":
        porcentaje_ipc = float(input("Ingrese el porcentaje de actualización del precio del alquiler: "))
        print("El precio del alquiler se actualizará según el Índice de Precios al Consumidor (IPC).")
    elif indice_actualizacion.lower() == "icl":
        porcentaje_icl = float(input("Ingrese el porcentaje de actualización del precio del alquiler: "))
        print("El precio del alquiler se actualizará según el Índice de Costo de Vida (ICL).")
    

    print("\n=========================================")
    print("DETALLES DE LA PROPIEDAD EN ALQUILER")
    print("=========================================")
    print("Tipo de propiedad: ", tipo_propiedad)
    print("Dirección: ", direccion)
    print("Decisión del propietario: ", decision)
    print("Precio de alquiler: $", precio)
    print("Duración del contrato: ", duracion, "meses")
    print("Actualización del precio: cada ", actualizacion, "meses")
    print("Índice de actualización: ", indice_actualizacion)
    if indice_actualizacion.lower() == "ipc":
        print("El precio del alquiler se actualizará según el IPC.")
        
        monto_aumento = precio * (porcentaje_ipc / 100)
        precio_actualizado = precio + monto_aumento
        
        print("-> El precio actualizado para el próximo tramo será de: $", precio_actualizado)
        
    elif indice_actualizacion.lower() == "icl":
        print("El precio del alquiler se actualizará según el ICL.")
        
        monto_aumento = precio * (porcentaje_icl / 100)
        precio_actualizado = precio + monto_aumento
        
        print("-> El precio actualizado para el próximo tramo será de: $", precio_actualizado)
