# 🎮 RPG Manager - Arquitectura MVC

Aplicación de consola para la gestión de personajes de juego de rol (RPG), desarrollada bajo el patrón arquitectónico **Modelo-Vista-Controlador (MVC)** utilizando **Python 3** y persistencia relacional en **MySQL**.

##  Requisitos e Infraestructura
* **Python 3.x** instalado.
* Servidor local de MySQL activo (XAMPP, WampServer o MySQL Installer).
* Librería de conexión de Python: `mysql-connector-python`.

## Configuración del Servidor de Datos
1. Inicie su gestor local de MySQL.
2. Ejecute el script SQL ubicado en `db/schema.sql` para instanciar la base de datos `rpg_manager` y poblar los datos iniciales de la demostración.
3. Las credenciales por defecto configuradas en `db/conexion.py` corresponden a:
   * **Host:** `localhost`
   * **User:** `root`
   * **Password:** `123456`
   * **Database:** `rpg_manager`

##  Instrucciones de Ejecución
Instale la dependencia del driver e inicie el programa desde la terminal raíz del proyecto:
```bash
pip install mysql-connector-python
python main.py