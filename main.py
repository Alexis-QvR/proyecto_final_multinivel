from controller.rpg_controller import RPGController
from view.rpg_view import RPGView

def ejecutar_aplicacion():
    controlador = RPGController()
    
    while True:
        opcion = RPGView.mostrar_menu()
        
        if opcion == "1":
            nombre, tipo = RPGView.pedir_datos_creacion()
            if nombre == "":
                RPGView.mostrar_mensaje(" El nombre no puede estar vacío.")
                continue
            resultado = controlador.crear_personaje(nombre, tipo)
            RPGView.mostrar_mensaje(resultado)
            
        elif opcion == "2":
            personajes = controlador.listar_personajes()
            RPGView.desplegar_lista(personajes)
            
        elif opcion == "3":
            nombre_b = RPGView.pedir_nombre_busqueda()
            personajes_encontrados = controlador.buscar_personaje_por_nombre(nombre_b)
            RPGView.desplegar_lista(personajes_encontrados)
            
        elif opcion == "4":
            try:
                id_p, nivel = RPGView.pedir_id_y_nivel()
                resultado = controlador.actualizar_nivel(id_p, nivel)
                RPGView.mostrar_mensaje(resultado)
            except ValueError:
                RPGView.mostrar_mensaje("❌ Error Crítico: Los campos ID y Nivel deben ser estrictamente numéricos.")
                
        elif opcion == "5":
            try:
                id_p = RPGView.pedir_id_eliminacion()
                resultado = controlador.eliminar_personaje(id_p)
                RPGView.mostrar_mensaje(resultado)
            except ValueError:
                RPGView.mostrar_mensaje(" El ID debe ser un número entero.")
                
        elif opcion == "6":
            RPGView.mostrar_mensaje("Saliendo del RPG Manager.")
            break
        else:
            RPGView.mostrar_mensaje("Opción no válida, digite un número del 1 al 6.")

if __name__ == "__main__":
    ejecutar_aplicacion()