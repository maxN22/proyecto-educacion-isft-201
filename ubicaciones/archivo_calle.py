import duckdb
import pandas as pd
import streamlit as st
import time
from ubicaciones.archivo_ciudad import Ciudad  


class Calle:
    def __init__(self, ruta_db='repositorio/db_educacion.duckdb'):
        self.ruta_db = ruta_db
        self.conn = duckdb.connect(database=self.ruta_db)

    def obtener_calles(self):
        query = """
        SELECT 
            calle.id_calle AS 'ID Calle',
            calle.nombre_calle AS 'Calle',
            ciudad_municipio.nombre_ciudad AS 'Ciudad'
        FROM calle
        JOIN ciudad_municipio ON calle.fk_ciudad = ciudad_municipio.id_ciudad
        """
        df_calles = self.conn.execute(query).fetchdf()
        return df_calles

    def insertar_calle(self, nombre_calle, clave_ciudad):
        query = "INSERT INTO calle (nombre_calle, fk_ciudad) VALUES (?, ?)"
        self.conn.execute(query, (nombre_calle, clave_ciudad))
        self.conn.commit()

    def actualizar_calle(self, nom_calle, id_calle, id_ciudad):
        query = "UPDATE calle SET nombre_calle = ?, fk_ciudad = ? WHERE id_calle = ?"
        self.conn.execute(query, (nom_calle, id_ciudad, id_calle))
        self.conn.commit()

class ComponentesCalle:
    def __init__(self):
        self.db_calle = Calle()
        self.db_ciudad = Ciudad()

    @st.dialog('Editar Calle')
    def editar_calle(self, nombre_calle, id_calle, nombre_ciudad, diccionario_ciudad):
        txt_editar_calle = st.text_input("Modificar nombre de la calle:", value=nombre_calle)
        tupla_ciudades = tuple(diccionario_ciudad.keys())
        indice_ciudad = tupla_ciudades.index(nombre_ciudad)
        editar_ciudad = st.selectbox("Seleccionar Ciudad/Municipio:", tupla_ciudades, index=indice_ciudad)
        id_ciudad_seleccionado = diccionario_ciudad[editar_ciudad]
        st.write(id_ciudad_seleccionado)
        if st.button('Guardar Calle'):
            if txt_editar_calle:
                self.db_calle.actualizar_calle(txt_editar_calle, id_calle, id_ciudad_seleccionado)
                st.success('Calle modificada con éxito')
                time.sleep(1.5)
                st.rerun()
            else:
                st.error('ERROR: Falta ingresar el nombre de la calle')

    def visualizar_calles(self):
        df_calles = self.db_calle.obtener_calles()
        diccionario_calle_seleccionada = st.dataframe(df_calles,
                                                      selection_mode='single-row',
                                                      on_select='rerun')

        if diccionario_calle_seleccionada['selection']['rows']:
            indice_calle_seleccionada = diccionario_calle_seleccionada['selection']['rows'][0]
            serie_calle = df_calles.loc[indice_calle_seleccionada]

            if st.button('Editar Calle'):
                df_ciudades = self.db_ciudad.obtener_ciudades()
                diccionario_ciudades = dict(zip(df_ciudades['Ciudad'], df_ciudades['ID Ciudad']))
                id_calle_seleccionada = int(serie_calle['ID Calle'])
                self.editar_calle(diccionario_ciudad=diccionario_ciudades,
                                  id_calle=id_calle_seleccionada,
                                  nombre_ciudad=str(serie_calle.loc['Ciudad']),
                                  nombre_calle=str(serie_calle.loc['Calle']))
        else:
            indice_calle_seleccionada = None

    def ingresar_calles(self):
        with st.form("formulario_calle", clear_on_submit=True):
            txt_calle = st.text_input('Ingrese el nombre de la calle', max_chars=55)
            df_ciudades = self.db_ciudad.obtener_ciudades()
            diccionario_ciudades = dict(zip(df_ciudades['Ciudad'], df_ciudades['ID Ciudad']))
            tupla_ciudades = tuple(diccionario_ciudades.keys())
            selector_ciudad = st.selectbox('Seleccionar Ciudad/Municipio:', tupla_ciudades)
            id_ciudad = diccionario_ciudades[selector_ciudad]

            if st.form_submit_button("Agregar Calle"):
                if txt_calle:
                    self.db_calle.insertar_calle(txt_calle, id_ciudad)
                    st.success('Calle agregada')
                    time.sleep(1.5)
                    st.rerun()
                else:
                    st.error('Falta ingresar el nombre de la calle')
                    time.sleep(2)


def main():    
    
    componente_calle = ComponentesCalle()
    componente_calle.visualizar_calles()
    componente_calle.ingresar_calles()
