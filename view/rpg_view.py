class RPGView:

    @staticmethod
    def mostrar_menu():
        print("\n=======================================")
        print("    SISTEMA RPG MANAGER - ARQ. MVC  ")
        print("=======================================")
        print("1. Crear un nuevo personaje")
        print("2. Listar todos los personajes")
        print("3. Buscar personaje por nombre")
        print("4. Actualizar nivel de un personaje")
        print("5. Eliminar un personaje por ID")
        print("6. Salir del programa")
        print("=======================================")
        return input("Seleccione una opción (1-6): ").strip()

    @staticmethod
    def pedir_datos_creacion():
        print("\n--- CREACIÓN DE PERSONAJE ---")
        nombre = input("Nombre del personaje: ").strip()
        print("Tipos disponibles: [1] Guerrero  [2] Mago  [3] Arquero")
        opc_tipo = input("Seleccione el número del tipo: ").strip()
        
        tipo = "Guerrero"
        if opc_tipo == "2": tipo = "Mago"
        elif opc_tipo == "3": tipo = "Arquero"
        
        return nombre, tipo

    @staticmethod
    def pedir_nombre_busqueda():
        return input("\nIngrese el nombre a buscar en la BD: ").strip()

    @staticmethod
    def pedir_id_y_nivel():
        print("\n--- ACTUALIZAR NIVEL ---")
        id_p = int(input("Ingrese el ID del personaje a modificar: "))
        nivel = int(input("Ingrese el NUEVO nivel numérico: "))
        return id_p, nivel

    @staticmethod
    def pedir_id_eliminacion():
        print("\n--- ELIMINAR PERSONAJE ---")
        return int(input("Ingrese el ID del personaje que desea eliminar: "))

    @staticmethod
    def mostrar_mensaje(mensaje):
        print(f"\n[NOTIFICACIÓN] {mensaje}")

    @staticmethod
    def desplegar_lista(lista_personajes):
        if lista_personajes is None:
            print("\n No se pueden mostrar datos porque la conexión a MySQL falló.")
            return
            
        if not lista_personajes:
            print("\n No se encontraron registros de personajes en la base de datos.")
            return

        print("\n=======================================================================")
        print(f"{'ID':<5} | {'NOMBRE':<15} | {'CLASE':<10} | {'NIVEL':<6} | {'HABILIDAD ESPECIAL (POLIMORFISMO)':<35}")
        print("=======================================================================")
        for p in lista_personajes:
            print(f"{p.id:<5} | {p.nombre:<15} | {p.tipo:<10} | {p.nivel:<6} | {p.habilidad_especial():<35}")
        print("=======================================================================")