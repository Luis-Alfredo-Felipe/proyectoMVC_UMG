import mysql.connector
from mysql.connector import Error

class Modelo:
    """
    Clase que encapsula toda la lógica de conexión y gestión de la base de datos MySQL.
    """

    def __init__(self, db_path=None):  # db_path ya no es relevante si usas MySQL, pero se mantiene por compatibilidad.
        print("Modelo: Inicializando gestión de la base de datos MySQL.")
        # La conexión y cursor NO se inicializan aquí, se crean y cierran en cada método.

    def _conectar(self):
        """Método privado para establecer la conexión a la base de datos MySQL."""
        try:
            conexion = mysql.connector.connect(
                host="localhost",
                user="root",
                password="P@ssw00rd2025",
                database="sistemacontrol"
            )
            if conexion.is_connected():
                return conexion
            return None
        except Error as e:
            # Si la conexión falla, solo imprime y retorna None.
            print(f"❌ Error al conectar con MySQL: {e}")
            return None

    # Registrar/Insertar
    def registrar_producto(self, codigo, descripcion, unidad, presentacion, estado, cantidad, precio, fecha):
        """Inserta un nuevo producto en la BD."""
        conexion = self._conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                query = """INSERT INTO producto
                           (codigo, descripcion, unidad, presentacion, estado, cantidad, precio, fecha)
                           VALUES (%s,%s,%s,%s,%s,%s,%s,%s)"""
                datos = (codigo, descripcion, unidad, presentacion, estado, cantidad, precio, fecha)
                cursor.execute(query, datos)
                conexion.commit()
                return True
            except Error as e:
                print(f"❌ Error al insertar producto: {e}")
                return False
            finally:
                if conexion and conexion.is_connected():
                    conexion.close()
        return False

    # Lectura (Para llenar la tabla/Treeview)
    def obtener_datos_para_tabla(self):
        """
        Consulta todos los productos y retorna una lista de tuplas con el orden
        (id_producto, codigo, descripcion, unidad, presentacion, precio, estado, fecha, cantidad).
        """
        try:
            conn = self._conectar()
            if not conn:
                return []

            cursor = conn.cursor()

            # CLAVE: Orden de la tupla para la vista: 9 campos
            consulta = """
            SELECT id_producto, codigo, descripcion, unidad, presentacion, 
                   precio, estado, fecha, cantidad 
            FROM producto
            """
            cursor.execute(consulta)

            productos = cursor.fetchall()

            cursor.close()
            conn.close()

            return productos

        except Error as err:
            print(f"❌ Error al obtener datos para tabla: {err}")
            return []  # Retorna una lista vacía si hay error

    # BÚSQUEDA (Para el formulario de Inventario)
    def buscar_producto(self, codigo=None, descripcion=None, fecha=None):
        conexion = self._conectar()
        if not conexion:
            return []

        try:
            # Usamos dictionary=True solo aquí si la vista de Inventario lo necesita.
            cursor = conexion.cursor(dictionary=True)
            query = "SELECT * FROM producto WHERE 1=1"
            valores = []

            if codigo is not None and codigo != "":
                query += " AND codigo LIKE %s"
                valores.append(f"{codigo}%")

            if descripcion:
                query += " AND descripcion LIKE %s"
                valores.append(f"%{descripcion}%")

            if fecha:
                query += " AND fecha = %s"
                valores.append(fecha)

            cursor.execute(query, valores)
            resultados = cursor.fetchall()
            return resultados

        except Error as e:
            print(f"❌ Error al buscar producto: {e}")
            return []
        finally:
            if conexion and conexion.is_connected():
                conexion.close()

    # Obtener por ID (Para la función seleccionar_producto del CRUD)
    def obtener_producto_por_id(self, producto_id):
        """
        Busca un producto por ID y devuelve una tupla con todos sus campos (los 9 campos).
        """
        conexion = self._conectar()
        if not conexion:
            return None

        try:
            cursor = conexion.cursor()
            # CLAVE: El SELECT debe coincidir con el orden de la tupla usada en la vista.
            consulta = """
            SELECT id_producto, codigo, descripcion, unidad, presentacion, 
                   precio, estado, fecha, cantidad 
            FROM producto 
            WHERE id_producto = %s
            """
            cursor.execute(consulta, (producto_id,))
            # fetchone() devuelve una tupla con el registro completo
            return cursor.fetchone()
        except Error as e:
            print(f"❌ Error al obtener producto por ID: {e}")
            return None
        finally:
            if conexion and conexion.is_connected():
                conexion.close()

    # Actualizar
    def modificar_producto(self, id_producto, codigo, descripcion, unidad, presentacion, estado, cantidad, precio,
                           fecha):
        """Modifica un producto existente usando su ID."""
        conexion = self._conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                query = """UPDATE producto SET 
                           codigo=%s, descripcion=%s, unidad=%s, presentacion=%s, 
                           estado=%s, cantidad=%s, precio=%s, fecha=%s 
                           WHERE id_producto=%s"""
                datos = (codigo, descripcion, unidad, presentacion, estado, cantidad, precio, fecha, id_producto)
                cursor.execute(query, datos)
                conexion.commit()
                return cursor.rowcount > 0
            except Error as e:
                print(f"❌ Error al modificar producto: {e}")
                return False
            finally:
                if conexion and conexion.is_connected():
                    conexion.close()
        return False

    # Eliminar
    def eliminar_producto(self, id_producto):
        """Elimina un producto usando su ID."""
        conexion = self._conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                query = "DELETE FROM producto WHERE id_producto = %s"
                cursor.execute(query, (id_producto,))
                conexion.commit()
                return cursor.rowcount > 0
            except Error as e:
                print(f"❌ Error al eliminar producto: {e}")
                return False
            finally:
                if conexion and conexion.is_connected():
                    conexion.close()
        return False

    # Login
    def validar_credenciales(self, usuario, contrasena):
        """Método de seguridad para el login."""
        if usuario == "admin" and contrasena == "12345":
            return True
        return False