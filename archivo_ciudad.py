import duckdb
import pandas as pd
import streamlit as st
import os
from dotenv import load_dotenv
import time


# Clase para manejar la conexión y operaciones con la tabla 'ciudad'
class Ciudad:
    def __init__(self, ruta_db = 'repositorio/db_educacion.duckdb'):
        self.ruta_db = ruta_db
        self.conn = duckdb.connect(database = self.ruta_db)

    def obtener_ciudades(self):
        query = "SELECT id_ciudad as 'ID Ciudad', nombre_ciudad as 'Nombre' FROM ciudad_municipio"
        df_ciudad = self.conn.execute(query).fetch_df()
        return df_ciudad
    
