#<>
#{}
#[]

def validar_texto(texto):
    return len(texto.strip()) >0

def validar_peso(peso):
    return (peso) >0.0

def validar_vacunas(vacunas):
    return (vacunas) >=0

# ---------- 2. LÓGICA DE NEGOCIO ----------

def buscar_mascota(codigo,salud):
    codigo = codigo.upper()
    if codigo in salud:
        return True
    return False

def vacunas_especie(especie, mascotas, salud):
    total_vacunas =0
    encontrado = False
    for codigo in mascotas:
        if mascotas [codigo] [1].lower() == especie.lower():
            encontrado = True
        
            total_vacunas += salud [codigo][1]

    if encontrado == True:
        print(f"La cantidad total de vacunas es: {total_vacunas}")
    
    else:
        print("Mascota no encontrada")  

def busqueda_peso(p_min, p_max, salud, mascotas):
    resultados = []
    for codigo in salud:
        peso_actual = salud[codigo][0]
        vacunas_actuales = salud[codigo][1]
        if peso_actual >= p_min and peso_actual <= p_max and vacunas_actuales > 0:
            nombre_mascota = mascotas[codigo][0]
            resultados.append(f"{nombre_mascota}--{codigo}")
            resultados.sort() 
    
    return resultados

def actualizar_peso(codigo, nuevo_peso, salud):
    if buscar_mascota(codigo, salud) == True:
        salud[codigo][0] = nuevo_peso
        return True
    return False

def agregar_mascota(codigo,nombre,especie,peso,vacunas,mascotas,salud):
    if buscar_mascota(codigo, salud) == True:
        return False
    
    mascotas[codigo.upper()] = [nombre, especie]
    salud[codigo.upper()] = [peso, vacunas]
    return True

def eliminar_mascota(codigo, mascotas, salud):
    if buscar_mascota(codigo, salud) == True:
        del mascotas[codigo.upper()]
        del salud[codigo.upper()]
        return True
    return False

def leer_opcion():
    while True:
        try:

            opcion = int(input("Ingrese su opcion:"))
    
            if opcion >= 1 and opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida.")       
        except ValueError:
            print("Debe seleccionar una opción válida.")

def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Vacunas por especie")
    print("2. Búsqueda por rango de peso")
    print("3. Actualizar peso")
    print("4. Agregar mascota")
    print("5. Eliminar mascota")
    print("6. Salir")
    print("====================================")

def main():
    mascotas = {
        "P001": ["Max", "Perro"],
        "G002": ["Luna", "Gato"],
        "P003": ["Rocky", "Perro"],
        "L004": ["Paco", "Loro"]
    }

    salud = {
        "P001": [15.5, 4],
        "G002": [4.2, 2],
        "P003": [20.1, 5],
        "L004": [0.8, 0]
    }
    while True:
        mostrar_menu()
        opcion = leer_opcion()
        if opcion == 1:
            especie = input("Ingrese especie:")
            vacunas_especie(especie, mascotas, salud)
        
        elif opcion == 2:
            try:
                p_min = float(input("Ingrese peso minimo:"))
                p_max = float(input("Ingrese peso maximo:"))
                resultados = busqueda_peso(p_min, p_max, salud, mascotas)
                if len (resultados) > 0:
                    for res in resultados:
                        print(res)
                else:
                    print("No se encontraron mascotas en este rango de peso.")
            except ValueError:
                print("Debe ingresar valores numéricos válidos.")
        
        elif opcion == 3:
            try:
                actualizar = input("Ingrese el codigo de la mascota a actualizar:")
                nuevo_peso = float(input("Ingrese el nuevo peso:"))
                if actualizar_peso(actualizar, nuevo_peso, salud) == True:
                    print("Peso actualizado correctamente.")
                else:
                    print("Mascota no encontrada.")
            except ValueError:
                print("Debe ingresar valores numéricos válidos.")   
        elif opcion == 4:
            codigo = input("Ingrese el codigo de la mascota:")
            nombre = input("Ingrese el nombre de la mascota:")
            especie = input("Ingrese la especie de la mascota:")
            try:
                peso = float(input("Ingrese el peso de la mascota:"))
                vacunas = int(input("Ingrese la cantidad de vacunas de la mascota:"))
                if agregar_mascota(codigo, nombre, especie, peso ,vacunas , mascotas, salud) == True:
                    print("Mascota agregada correctamente.")
                else:
                    print("El codigo de la mascota ya existe.")
            except ValueError:
                print("Debe ingresar valores numéricos válidos.")   
        
        elif opcion == 5:
            eliminar = input("Ingrese el codigo de la mascota a eliminar:")
            if eliminar_mascota(eliminar,mascotas,salud) == True:
                print("Mascota eliminada correctamente.")
            else:
                print("Mascota no encontrada.")
        elif opcion == 6:
            print("Saliendo del programa...")
            break 
if __name__ == "__main__":
    main()
