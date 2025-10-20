import duckdb
import pandas as pd
import streamlit as st
import os
import time

from dotenv import load_dotenv
from ubicaciones.archivo_provincia import Provincia
from ubicaciones.archivo_pais import Pais


# Clase para manejar la conexión y operaciones con la tabla 'ciudad'
class Ciudad:
    def __init__(self, ruta_db = 'repositorio/db_educacion.duckdb'):
        self.ruta_db = ruta_db
        self.conn = duckdb.connect(database = self.ruta_db)

    def obtener_ciudades(self):
        query = "SELECT id_ciudad as 'ID Ciudad', nombre_ciudad as 'Ciudad' FROM ciudad_municipio"
        df_ciudad = self.conn.execute(query).fetch_df()
        return df_ciudad


    def obtener_ciudades_por_provincia(self, fk_provincia):
        query = "SELECT id_ciudad as 'ID Ciudad', nombre_ciudad as 'Nombre' FROM ciudad_municipio WHERE fk_provincia = ?"
        df_ciudad = self.conn.execute(query, (fk_provincia,)).fetch_df()
        return df_ciudad

class ComponentesCiudad:
    def __init__(self):
        self.db_pais = Pais()
        self.db_provincia = Provincia()
        self.db_ciudad = Ciudad()


    def visualizar_ciudades(self):
        df_ciudades = self.db_ciudad.obtener_ciudades()
        st.dataframe(df_ciudades,
                        height=250,
                        hide_index= True)
    
    def ingresar_ciudades(self):
        _contenedor_formulario = st.container(border=True)
        with _contenedor_formulario:
            txt_ciudad = st.text_input("Ingrese el nombre de la ciudad o municipio: ", max_chars = 45)
            
            df_pais = self.db_pais.obtener_paises()
            dic_paises = dict(zip(df_pais['Nombre'],df_pais['ID País']))
            lista_paises = list(dic_paises.keys())
            
            select_pais = st.selectbox("Ingrese un país de la lista: ",lista_paises)            
            id_pais = dic_paises[select_pais]

            df_provincias = self.db_provincia.obtener_provincias_por_pais(id_pais)
            dic_provincias = dict(zip(df_provincias['Provincia'],df_provincias['ID Provincia']))
            lista_provincias = list(dic_provincias.keys())
            select_provincia = st.selectbox('Seleccione una Provincia/Estado/Departamento: ',lista_provincias)

            btn_guardar_ciudad = st.button('Guardar Ciudad', type='secondary', help='Botón para guardar una ciudad', icon=':material/database_upload:')

def main_ciudad():
    objeto_ciudad = ComponentesCiudad()
    objeto_ciudad.visualizar_ciudades()
    objeto_ciudad.ingresar_ciudades()