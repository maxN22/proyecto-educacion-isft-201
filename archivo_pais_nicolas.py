import duckdb
import pandas as pd
import streamlit as st
import os
import time

# ================================================
# Clases para la gestión de la entidad País
# ================================================

ruta ='repositorio/db_educacion.duckdb'

class Pais:
    def __init__(self, ruta_db=ruta):
        self.ruta_db = ruta_db
        self.conn = duckdb.connect(database=self.ruta_db)

    def obtener_paises(self):
        query = """SELECT db_educacion.main.pais.id_pais as 'ID País', db_educacion.main.pais.nombre_pais as 'Nombre' 
                    FROM db_educacion.main.pais ORDER BY db_educacion.main.pais.nombre_pais"""
        df_pais = self.conn.execute(query).fetch_df()
        return df_pais

    def insertar_pais(self, nom_pais):
        query = "INSERT INTO pais (nombre_pais) VALUES (?)"
        self.conn.execute(query, (nom_pais,))
        self.conn.commit()

    def actualizar_pais(self, nom_pais, id_pais):
        query = "UPDATE pais SET nombre_pais = ? WHERE id_pais = ?"
        self.conn.execute(query, (nom_pais, id_pais))
        self.conn.commit()

class ComponentesPais:
    def __init__(self):
        self.db = Pais()

    @st.dialog('Editar País')
    def formulario_editar_pais(self, serie_pais):
        nombre_pais = serie_pais.loc['Nombre']
        nuevo_nombre_pais = st.text_input('Ingresar nuevo nombre: ', value=nombre_pais, max_chars=45)
        if st.button('Guardar'):
            if nuevo_nombre_pais:
                id_pais = int(serie_pais.loc['ID País'])
                self.db.actualizar_pais(nuevo_nombre_pais, id_pais)
                st.success('Los datos fueron ingresados correctamente')
                time.sleep(1.5)
                st.rerun()
            else:
                st.error('Falta el nombre del país')
                time.sleep(1.5)

    def visualizar_paises(self):
        df_paises = self.db.obtener_paises()
        if df_paises.empty:
            st.warning("No hay países registrados en la base de datos.")
        else:
            busqueda_paises = st.text_input("Ingresar un pais para buscar: ")
            df_paises = df_paises[df_paises['Nombre'].str.contains(busqueda_paises, case=False, na=False)]

            diccionario_seleccion = st.dataframe(df_paises,
                                                 height=250,
                                                 use_container_width=True,
                                                 selection_mode="single-row",
                                                 on_select="rerun",
                                                 hide_index=True)
            
            indice_seleccionado = diccionario_seleccion['selection']['rows'][0] if diccionario_seleccion['selection']['rows'] else -1

            if indice_seleccionado > -1:
                if st.button('Editar'):
                    serie_pais_seleccionado = df_paises.loc[indice_seleccionado]
                    self.formulario_editar_pais(serie_pais_seleccionado)

    def formulario_ingresar_paises(self):
        with st.form("formulario_pais", clear_on_submit=True):
            with st.container(height=200, border=False):
                st.write("#### Registrar Nuevo País")
                nombre_pais = st.text_input("Nombre del País: ", max_chars=50)
                if st.form_submit_button("Registrar País"):
                    if nombre_pais:
                        self.db.insertar_pais(nombre_pais)
                        st.success(f"El país {nombre_pais} fue registrado exitosamente. 😎")
                        time.sleep(2.5)
                        st.rerun()
                    else:
                        st.error("Por favor, ingrese un nombre de país válido.")

# ================================================
# Nueva clase para reportes con JOIN
# ================================================

class ReportesPaises:
    def __init__(self, ruta_db = ruta):
        self.ruta_db = ruta_db
        self.conn = duckdb.connect(database=self.ruta_db)

    def provincias_por_pais(self):
        """Devuelve una tabla con el número de provincias por cada país."""
        query = """
            SELECT
                T2.nombre_pais AS "País",
                COUNT(T1.fk_pais) AS "Provincias Registradas"
            FROM db_educacion.pais AS T2
            JOIN db_educacion.provincia_estado AS T1
            ON T1.fk_pais = T2.id_pais
            GROUP BY T2.nombre_pais
        """
        df_reporte = self.conn.execute(query).fetch_df()
        return df_reporte

# ================================================
# Función principal de la aplicación Streamlit
# ================================================

def main():
    st.set_page_config(
        page_title="Aplicación de Gestión Educativa",
        layout="wide"
    )
    objeto_pais = ComponentesPais()
    objeto_reporte = ReportesPaises()

    # Mostramos el reporte en una barra lateral
    st.sidebar.header("📊 Reporte por País")
    df_provincias = objeto_reporte.provincias_por_pais()
    if not df_provincias.empty:
        st.sidebar.dataframe(df_provincias, use_container_width=True, hide_index=True)
    else:
        st.sidebar.warning("No hay provincias registradas para generar el reporte.")

    columna_agregar_pais, columna_visualizar_pais = st.columns([1.5, 2])

    with columna_agregar_pais:
        objeto_pais.formulario_ingresar_paises()

    with columna_visualizar_pais:
        objeto_pais.visualizar_paises()

if __name__ == "__main__":
    main()