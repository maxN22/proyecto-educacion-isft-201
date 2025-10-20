import duckdb
import pandas as pd
import streamlit as st
from datetime import datetime

from ubicaciones.archivo_pais import Pais
from pages.archivo_persona import Persona
from ubicaciones.archivo_provincia import Provincia
from ubicaciones.archivo_ciudad import Ciudad

class Profesor(Persona):
    def __init__(self, ruta_db="repositorio/db_educacion.duckdb"):
        super().__init__()
        self.ruta_db = ruta_db
        self.conn = duckdb.connect(database=self.ruta_db)

    def insertar_persona(self, matricula, nombre, apellido, dni, fecha_nacimiento, genero, email, contraseña, fk_direccion):
        query = """
            INSERT INTO persona (
                matricula_persona, nombre_persona, apellido_persona,
                dni_persona, fecha_nac_persona, genero_persona,
                email_persona, contraseña_persona, fk_direccion
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        self.conn.execute(query, (str(matricula), str(nombre), str(apellido)))

    def insertar_profesor(self, matricula, fecha_ingreso):
        query = """
            INSERT INTO profesor (matricula_persona, fecha_ingreso_profesor)
            VALUES (?, ?)
        """
        self.conn.execute(query, (str(matricula), str(fecha_ingreso)))

    def modificar_profesor(self, matricula, nueva_fecha):
        query = """
            UPDATE profesor
            SET fecha_ingreso_profesor = ?
            WHERE matricula_persona = ?
        """
        self.conn.execute(query, (str(nueva_fecha), str(matricula)))

    def listar(self):
        query = """
        SELECT  profesor.matricula_persona,
                profesor.fecha_ingreso_profesor,
                persona.nombre_persona,
                persona.apellido_persona,
                persona.dni_persona,
                persona.fecha_nac_persona,
                persona.genero_persona,
                persona.email_persona,
                pais.nombre_pais,
                provincia_estado.nombre_provincia,
                ciudad_municipio.nombre_ciudad,
                calle.nombre_calle,
                direccion.numero_direccion,
                direccion.departamento,
                titulo_superior.nombre_titulo
            FROM profesor 
            JOIN persona ON persona.matricula_persona = profesor.matricula_persona
            JOIN profesor_has_titulo ON profesor_has_titulo.fk_matricula_profesor = persona.matricula_persona
            JOIN titulo_superior ON titulo_superior.id_titulo = profesor_has_titulo.fk_titulo
            JOIN direccion ON persona.fk_direccion = direccion.id_direccion
            JOIN calle ON direccion.fk_calle = calle.id_calle
            JOIN ciudad_municipio ON calle.fk_ciudad = ciudad_municipio.id_ciudad
            JOIN provincia_estado ON ciudad_municipio.fk_provincia = provincia_estado.id_provincia
            JOIN pais ON provincia_estado.fk_pais = pais.id_pais;
        """
        return self.conn.execute(query).fetch_df()
    
    def asignar_titulo(self, matricula, id_titulo):
        query = """
            INSERT INTO profesor_has_titulo (fk_matricula_profesor, fk_titulo)
            VALUES (?, ?)
        """
        self.conn.execute(query, (str(matricula), int(id_titulo)))

    def asignar_catedra(self, matricula, id_catedra):
        query = """
            INSERT INTO profesor_has_catedra (fk_profesor, fk_catedra)
            VALUES (?, ?)
        """
        self.conn.execute(query, (str(matricula), int(id_catedra)))



# -----------------------
class ComponentesProfesor:
    def __init__(self):
        self.db = Profesor()
        self.db_pais = Pais()
        self.db_ciudad = Ciudad()
        # self.db_direccio = Direccion()
        #Direccion
        #Calle
        #Ciudad
        #Provincia
        #Pais

    def ingresar_profesor(self):
        st.write("### Registrar Nuevo Profesor")
        matricula = st.text_input("Matrícula de la persona", key="input_matricula")
        fecha_ingreso = st.date_input("Fecha de Ingreso", value=datetime.today().date(), key="input_fecha_ingreso")
        nombre = st.text_input("Ingrese el nombre del profesor: ", max_chars=45)
        dic_ciudad = dict(zip(self.db_ciudad['Nombre'], self.db_ciudad['ID Ciudad']))
        lista_ciudad = list(dic_ciudad)
        select_ciudad = st.selectbox("Ingrese la ciudad: ", options=lista_ciudad)
        if st.button("Guardar Profesor", key="btn_guardar_profesor"):
            try:
                self.db.insertar_profesor(matricula, fecha_ingreso)
                st.success(f"Profesor {matricula} registrado con éxito.")
                st.rerun()
            except Exception as e:
                st.error(f"Error al registrar: {e}")

    def visualizar_profesores(self):
        st.write("### Lista de Profesores")
        df = self.db.listar()
        if df.empty:
            st.warning("No hay profesores registrados.")
        else:
            dic_seleccion = st.dataframe(df, 
                                use_container_width=True,
                                hide_index=True,
                                selection_mode= 'single-row',
                                on_select='rerun'
                                )
            st.write(dic_seleccion)

#     def modificar_profesor_fecha(self):
#         st.write("### Modificar Fecha de Ingreso del Profesor")
#         df = self.db.listar_profesores()
#         if not df.empty:
#             st.dataframe(df, use_container_width=True, hide_index=True)
#             matricula = st.text_input("Matrícula del profesor a modificar", key="input_modificar_matricula")
#             nueva_fecha = st.date_input("Nueva Fecha de Ingreso", value=datetime.today().date(), key="input_modificar_fecha")
#             if st.button("Actualizar Fecha", key="btn_actualizar_fecha"):
#                 try:
#                     self.db.modificar_profesor(matricula, nueva_fecha)
#                     st.success("Fecha de ingreso actualizada con éxito.")
#                     st.rerun()
#                 except Exception as e:
#                     st.error(f"Error al actualizar: {e}")
#         else:
#             st.warning("No hay profesores registrados.")

#     def asignar_titulo(self):
#         st.write("### Asignar Título a Profesor")
#         profesores_df = self.db.listar_profesores()
#         titulos_df = self.db.obtener_titulos_superiores()
#         if profesores_df.empty or titulos_df.empty:
#             st.warning("No hay profesores o títulos para asignar.")
#             return
#         profesor_sel = st.selectbox(
#             "Selecciona un Profesor",
#             profesores_df["matricula_persona"].tolist(),
#             key="sel_profesor_titulo"
#         )
#         titulo_sel = st.selectbox(
#             "Selecciona un Título",
#             titulos_df["id_titulo"].tolist(),
#             key="sel_titulo"
#         )
#         if st.button("Asignar Título", key="btn_asignar_titulo"):
#             try:
#                 self.db.asignar_titulo(profesor_sel, titulo_sel)
#                 st.success("Título asignado correctamente.")
#                 st.rerun()
#             except Exception as e:
#                 st.error(f"Error al asignar el título: {e}")

#     def asignar_catedra(self):
#         st.write("### Asignar Cátedra a Profesor")
#         profesores_df = self.db.listar_profesores()
#         catedras_df = self.db.obtener_catedras()
#         if profesores_df.empty or catedras_df.empty:
#             st.warning("No hay profesores o cátedras para asignar.")
#             return
#         profesor_sel = st.selectbox(
#             "Selecciona un Profesor",
#             profesores_df["matricula_persona"].tolist(),
#             key="sel_profesor_catedra"
#         )
#         catedra_sel = st.selectbox(
#             "Selecciona una Cátedra",
#             catedras_df["id_catedra"].tolist(),
#             key="sel_catedra"
#         )
#         if st.button("Asignar Cátedra", key="btn_asignar_catedra"):
#             try:
#                 self.db.asignar_catedra(profesor_sel, catedra_sel)
#                 st.success("Cátedra asignada correctamente.")
#                 st.rerun()
#             except Exception as e:
#                 st.error(f"Error al asignar la cátedra: {e}")

#     def consulta_general(self):
#         st.write("### Consulta General de Profesores")
#         df = self.db.consulta_general()
#         if df.empty:
#             st.warning("No hay registros disponibles.")
#         else:
#             st.dataframe(df, use_container_width=True, hide_index=True)

# -----------------------

# -----------------------
def main_profesor():
    objeto = ComponentesProfesor()
    objeto.visualizar_profesores()

if __name__ == "__main__":
    main_profesor()
