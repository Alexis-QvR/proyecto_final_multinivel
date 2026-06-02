from db.conexion import obtener_conexion
from model.personajes import Guerrero, Mago, Arquero

class RPGController:
    
    def crear_personaje(self, nombre, tipo):
        if tipo not in ["Guerrero", "Mago", "Arquero"]:
            return "Tipo de personaje no válido."
        
        conexion = obtener_conexion()
        if not conexion:
            return "No se pudo conectar a la Base de Datos."
        
        try:
            cursor = conexion.cursor()
            query = "INSERT INTO personajes (nombre, tipo, nivel) VALUES (%s, %s, 1)"
            cursor.execute(query, (nombre, tipo))
            conexion.commit()
            return f"¡Personaje '{nombre}' ({tipo}) creado exitosamente en la BD!"
        except Exception as e:
            return f"Error interno al insertar: {str(e)}"
        finally:
            conexion.close()

    def listar_personajes(self):
        conexion = obtener_conexion()
        if not conexion:
            return None 
        
        personajes = []
        try:
            cursor = conexion.cursor()
            cursor.execute("SELECT id, nombre, tipo, nivel FROM personajes")
            for (id_p, nombre, tipo, nivel) in cursor.fetchall():
                
                if tipo == "Guerrero": obj = Guerrero(id_p, nombre, nivel)
                elif tipo == "Mago": obj = Mago(id_p, nombre, nivel)
                else: obj = Arquero(id_p, nombre, nivel)
                personajes.append(obj)
            return personajes
        except Exception:
            return []
        finally:
            conexion.close()

    def buscar_personaje_por_nombre(self, nombre_busqueda):
        conexion = obtener_conexion()
        if not conexion:
            return None
        
        personajes = []
        try:
            cursor = conexion.cursor()
            query = "SELECT id, nombre, tipo, nivel FROM personajes WHERE nombre LIKE %s"
            cursor.execute(query, (f"%{nombre_busqueda}%",))
            for (id_p, nombre, tipo, nivel) in cursor.fetchall():
                if tipo == "Guerrero": obj = Guerrero(id_p, nombre, nivel)
                elif tipo == "Mago": obj = Mago(id_p, nombre, nivel)
                else: obj = Arquero(id_p, nombre, nivel)
                personajes.append(obj)
            return personajes
        except Exception:
            return []
        finally:
            conexion.close()

    def actualizar_nivel(self, id_personaje, nuevo_nivel):
        if nuevo_nivel < 1:
            return "El nivel debe ser mayor o igual a 1."
            
        conexion = obtener_conexion()
        if not conexion:
            return " Conexión fallida con MySQL."
        
        try:
            cursor = conexion.cursor()
            query = "UPDATE personajes SET nivel = %s WHERE id = %s"
            cursor.execute(query, (nuevo_nivel, id_personaje))
            conexion.commit()
            
            if cursor.rowcount == 0:
                return f" El ID {id_personaje} no existe en la base de datos."
            return f"Nivel del personaje con ID {id_personaje} actualizado a {nuevo_nivel}"
        except Exception as e:
            return f" Error al actualizar: {str(e)}"
        finally:
            conexion.close()

    def eliminar_personaje(self, id_personaje):
        conexion = obtener_conexion()
        if not conexion:
            return " Error de Persistencia: Conexión fallida con MySQL."
        
        try:
            cursor = conexion.cursor()
            query = "DELETE FROM personajes WHERE id = %s"
            cursor.execute(query, (id_personaje,))
            conexion.commit()
            
            if cursor.rowcount == 0:
                return f"Imposible eliminar. El ID {id_personaje} no existe."
            return f" Personaje con ID {id_personaje} eliminado correctamente de la BD"
        except Exception as e:
            return f" Error al eliminar: {str(e)}"
        finally:
            conexion.close()