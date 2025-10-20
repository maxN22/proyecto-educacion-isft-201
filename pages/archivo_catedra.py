import duckdb
import pandas as pd
import streamlit as st
import time

class DBManager:
    def __init__(self, ruta_db='repositorio/db_educacion.duckdb'):
        self.ruta_db = ruta_db
        self.conn = duckdb.connect(database=self.ruta_db)

    def obtener_catedras(self):
        query = """
        SELECT 
            c.id_catedra AS "ID Cátedra", 
            c.nombre_catedra AS "Nombre Cátedra", 
            ca.nombre_carrera AS "Carrera",
            c.fk_carrera AS "ID Carrera"
        FROM catedra AS c
        JOIN carrera AS ca ON c.fk_carrera = ca.id_carrera
        ORDER BY "Nombre Cátedra";
        """
        df_catedras = self.conn.execute(query).fetch_df()
        return df_catedras

    def obtener_carreras(self):
        query = "SELECT id_carrera, nombre_carrera FROM carrera ORDER BY nombre_carrera"
        df_carreras = self.conn.execute(query).fetch_df()
        return df_carreras

    def insertar_catedra(self, nombre_catedra, fk_carrera):
        query = "INSERT INTO catedra (nombre_catedra, fk_carrera) VALUES (?, ?)"
        self.conn.execute(query, (nombre_catedra, fk_carrera))
        self.conn.commit()

    def actualizar_catedra(self, id_catedra, nombre_catedra, fk_carrera):
        query = "UPDATE catedra SET nombre_catedra = ?, fk_carrera = ? WHERE id_catedra = ?"
        self.conn.execute(query, (nombre_catedra, fk_carrera, id_catedra))
        self.conn.commit()

class ComponentesCatedra:
    def __init__(self):
        self.db = DBManager()
        self.carreras = self.db.obtener_carreras()

    @st.dialog("Editar Cátedra")
    def formulario_editar_catedra(self, serie_catedra):
        nombre_actual = serie_catedra.loc["Nombre Cátedra"]
        carrera_actual = serie_catedra.loc["Carrera"]
        id_carrera_actual = int(serie_catedra.loc["ID Carrera"])

        st.subheader(f"Editando la Cátedra: {nombre_actual}")
        
        carrera_nombres = self.carreras["nombre_carrera"].tolist()
        indice_carrera = carrera_nombres.index(carrera_actual) if carrera_actual in carrera_nombres else 0
        
        nuevo_nombre = st.text_input("Ingresar nuevo nombre: ", value=nombre_actual, max_chars=45)
        nueva_carrera_nombre = st.selectbox("Seleccionar Carrera:", options=carrera_nombres, index=indice_carrera)
        
        if st.button("Guardar"):
            if nuevo_nombre:
                id_catedra = int(serie_catedra.loc["ID Cátedra"])
                nueva_fk_carrera = self.carreras.loc[self.carreras["nombre_carrera"] == nueva_carrera_nombre, "id_carrera"].iloc[0]
                self.db.actualizar_catedra(id_catedra, nuevo_nombre, int(nueva_fk_carrera))
                st.success("La cátedra se actualizó correctamente ✅")
                time.sleep(1.5)
                st.rerun()
            else:
                st.error("Por favor, ingrese un nombre de cátedra válido.")
                time.sleep(1.5)

    def visualizar_catedras(self):
        df_catedras = self.db.obtener_catedras()
        if df_catedras.empty:
            st.warning("No hay cátedras registradas en la base de datos.")
            return

        busqueda = st.text_input("Ingresar un nombre de cátedra para buscar: ")
        if busqueda:
            df_catedras = df_catedras[df_catedras["Nombre Cátedra"].str.contains(
                busqueda, case=False, na=False)]

        seleccion = st.dataframe(
            df_catedras,
            height=300,
            use_container_width=True,
            selection_mode="single-row",
            on_select="rerun",
            hide_index=True
        )

        if seleccion["selection"]["rows"]:
            indice_seleccionado = seleccion["selection"]["rows"][0]
            serie_catedra_seleccionada = df_catedras.iloc[indice_seleccionado]
            if st.button("Editar cátedra seleccionada ✏️"):
                self.formulario_editar_catedra(serie_catedra_seleccionada)

    def formulario_ingresar_catedra(self):
        if self.carreras.empty:
            st.warning("No hay carreras registradas. Por favor, registre una carrera primero.")
            return

        with st.form("formulario_catedra", clear_on_submit=True):
            st.write("#### Registrar Nueva Cátedra")
            nombre_catedra = st.text_input("Nombre de la Cátedra:", max_chars=45)
            
            carrera_nombres = self.carreras["nombre_carrera"].tolist()
            carrera_elegida = st.selectbox("Seleccionar Carrera:", options=carrera_nombres)
            
            if st.form_submit_button("Registrar Cátedra"):
                if nombre_catedra and carrera_elegida:
                    fk_carrera = int(self.carreras.loc[self.carreras["nombre_carrera"] == carrera_elegida, "id_carrera"].iloc[0])
                    self.db.insertar_catedra(nombre_catedra, fk_carrera)
                    st.success(f"La cátedra '{nombre_catedra}' se registró exitosamente. 🎉")
                    time.sleep(2.5)
                    st.rerun()
                else:
                    st.error("Por favor, complete todos los campos.")

def main():
    st.set_page_config(
        page_title="Gestión de Cátedras",
        layout="wide"
    )
    
    st.title("Sistema de Gestión de Cátedras")
    # st.image('https://mermaid.ink/img/p-eyJyZXF1aXJlbWVudHMiOnsidGhlbWUiOiJkZWZhdWx0In0sInR5cGUiOiJzZXF1ZW5jZSIsImNvZGUiOiJzZXF1ZW5jZURpYWdyYW0KVGlsZSBJbnRlcmZheiBkZSBBZ3JlZ2FyIENhdGVkcmFzXG5cblBhcnRpY2lwYW50IHN0cmVhbWxpdCBhcyBTdHJlYW1saXQgQXBwXG5cbmFjdGl2YXRlIFN0cmVhbWxpdCBBcHAgY29uIFNlcnZlclxuXG5TdHJlYW1saXQgQXBwLT4-RHVja0RCOiBpbnNlcnRhciBjYXRlZHJhIChjb24gbm9tYnJlKSBlbiBsYSB0YWJsYSBjYXRlZHJhXG5cbnBhcnRpY2lwYW50IChjcmVhdGUgc29tZS4uLikgcGFyYSAuc29tZSBzdHJlYW1saXQgY29tcG9uZW50XG5cblN0cmVhbGl0IEFwcC0-PkR1Y2tEQjogc2VsZWN0YXIgc29tZSBjb21wb25lbnQgdG8gc2hvd1xuXG5TdHJlYW1saXQgQXBwLT4-RHVja0RCOiB1cGRhdGVhciBjYXRlZHJhIChjb24gbm9tYnJlIHkgaWQgYWN0dWFsKSBlbiBsYSB0YWJsYSBlZGl0YXIuXG5cbmxvb3AgRGVidWc6IFZpc2l0YWxpemFjYSBsb3MgZGF0b3NcbkVuZCBzb24=', width=700)
    
    objeto_catedra = ComponentesCatedra()

    columna_agregar, columna_visualizar = st.columns([1.5, 2])

    with columna_agregar:
        objeto_catedra.formulario_ingresar_catedra()

    with columna_visualizar:
        objeto_catedra.visualizar_catedras()

if __name__ == "__main__":
    main()