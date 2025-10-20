import duckdb
import pandas as pd
import streamlit as st
import os
from pages.archivo_directivo import Directivo
import time
#CREATE TABLE IF NOT EXISTS directivo_has_titulo (
#    fk_matricula_directivo VARCHAR(45) NOT NULL,
#    fk_titulo INTEGER NOT NULL,
#    PRIMARY KEY (fk_matricula_directivo, fk_titulo),
#    FOREIGN KEY (fk_matricula_directivo) REFERENCES directivo(matricula_directivo),
#    FOREIGN KEY (fk_titulo) REFERENCES titulo_superior(id_titulo)
#);

class Titulo:
    #METODO INICIALIZADOR
    #ESTABLEZCO MI CONEXION
    def __init__(self,ruta_db='db.educacion.duckdb'):
        self.ruta_db =ruta_db
        self.conn=duckdb.connect(database=self.ruta_db)

    def obtener_titulo(self):
        query=""""SELECT
                        titulo.titulo_directivo as'ID',
                        titulo.nombre_titulo as 'NOMBRE TITULO',

                        """
    
    def insertar_titulo(self,nombre):
        query="INSERT INTO titulo (nombre_titulo) VALUES (?)"
        #EJECUTO MI QUERY
        self.conn.execute(query,(nombre,))
        #COMPROMETO LA EJECUCION PARA INSERTAR DATOS
        self.conn.commit()

    def actualizar_titulo(self,nombre_titulo,titulo_directivo):
        query="UPDATE titulo SET nombre_titulo=? WHERE titulo_directivo=?"
        #ESTABLEZCO UNA CONEXION PARA JECUTAR MI QUERY
        self.conn.execute(query,nombre_titulo,titulo_directivo)
        #COMPROMETO LA EJECUCION PARA ACTUALIZAR
        self.conn.commit()


#INSTANCIO MI CLASE, PERMITIENDO UTILIZAR
#SUS METODOS Y ATRIBUTOS 
class ComponentesTitulos():
    def __init__(self):
        self.db_titulo=Titulo()

    #ME VA A MOSTRAR UN CUADRO PARA EDITAR
    @st.dialog('Editar Titulo')
    def formulario_editar_titulo(self,serie_titulo):
        nombre_titulo=serie_titulo.loc['NOMBRE TITULO']
        nuevo_nombre_titulo=st.text_input('Ingrese el nuevo nombre titulo: ',value=nombre_titulo, max_chars=45)
        if st.button('Guardar Cambios'):
            titulo_directivo=str(serie_titulo.loc['TITULO'])
            #HAGO USO DEL METODO DE LA CLASE INSTANCIADA 
            self.db.actualizar_directivo(nuevo_nombre_titulo,titulo_directivo)
            st.succes('Datos ingresados correctamente')
            #TIEMPO EN EL QUE APARECERA EL MENSAJE DE GUARDADO
            time.sleep(1.5)
            #SE ACTUALIZAN DATOS
            st.rerun

    def visualizar_titulo(self):
        #GENERO UN DF, LLAMANDO A SELF
        #PERMITIENDO USAR LOS METODOS DE LA CLASE INSTANCIADA
        df_titulo=self.db.obtener_directivos()
        if df_titulo.empty:
            st.warning("No hay titulos registrados")
        else:
            dic_seleccion=st.dataframe(df_titulo,
                                       height=300,
                                       use_container_width=True,
                                       selection_mode="single-row",
                                       on_select="rerun",
                                       hide_index=True)
            indice_seleccionado=dic_seleccion






