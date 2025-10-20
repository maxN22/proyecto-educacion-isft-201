import duckdb


# Clase para manejar la conexión y operaciones con la tabla 'pais'
class Direccion:
    def __init__(self, ruta_db = 'repositorio/db_educacion.duckdb'):
        self.ruta_db = ruta_db
        self.conn = duckdb.connect(database = self.ruta_db)

    def obtener_direccion_por_calle(self, fk_calle):
        query = "SELECT id_direccion, numero_direccion, departamento, fk_calle FROM direccion WHERE fk_calle = ?"
        df_calle = self.conn.execute(query, (fk_calle,)).fetch_df()
        return df_calle

