import pandas as pd
import duckdb
import streamlit as st #componentes graficos que vamos a utilizar en el navegador
import time
import os

#tabla persona -> ingresar y visualizar
#tabla directivo -> ingresar y visualizar
#tabla directivo_has_titulo -> ingresar
#tabla titutlo_superior -> llenar selectbox
#tabla pais -> llenar selectbox
#tabla provincia_estado -> llenar selectbox
#tabla ciudad_municipio -> llenar selectbox
#tabla calle -> llenar selectbox
#tabla direccion -> llenar selectbox


class Directivo:
    #ESTABLEZCO MI CONEXION
    #Hay que verificar si tienen la base de datos en un directorio
    def __init__(self,ruta_db="repositorio/db_educacion.duckdb"):
        self.ruta_db = ruta_db
        self.conn=duckdb.connect(database = self.ruta_db)

    def obtener_directivo(self):
        query = """
        -- CON EL AS ESTAMOS ESTAMOS PONIENDO UN ALIAS 
        -- Y RENOMBRANDO LAS COLUMNAS
        SELECT 
        -- DE DIRECIVO ESTAMOS SACANDO LA MATRICULA 
            directivo.matricula_directivo as 'MATRICULA', 
            persona.nombre_persona as 'NOMBRE',
            persona.apellido_persona as 'APELLIDO',
            persona.dni_persona as 'DNI',
            persona.fecha_nac_persona as 'FECHA DE NACIMIENTO',
            persona.genero_persona as 'GENERO',
            persona.email_persona as 'EMAIL',
            persona.contraseña_persona as 'PASS',
            persona.fk_direccion as 'DIRECCION',
            pais.nombre_pais as 'PAIS',
            provincia_estado.nombre_provincia as 'PROVINCIA',
            ciudad_municipio.nombre_ciudad as'CIUDAD',
            calle.nombre_calle as 'CALLE',
            direccion.numero_direccion as'DIRECCION',
            direccion.departamento as 'DEPARTAMENTO',
            titulo_superior.nombre_titulo as'TITULO'

        FROM persona
            -- Siempre unimos el id de la tabla de mayor jerarquía con la fk de la tabla de menor jerarquía
            JOIN directivo ON persona.matricula_persona = directivo.matricula_directivo
            JOIN direccion ON persona.fk_direccion=direccion.id_direccion
            JOIN calle ON direccion.fk_calle=calle.id_calle
            JOIN ciudad_municipio ON calle.fk_ciudad=ciudad_municipio.id_ciudad
            JOIN provincia_estado ON ciudad_municipio.fk_provincia=provincia_estado.id_provincia
            JOIN pais ON provincia_estado.fk_pais=pais.id_pais
            JOIN directivo_has_titulo ON directivo.matricula_directivo=directivo_has_titulo.fk_matricula_directivo
            JOIN titulo_superior ON directivo_has_titulo.fk_titulo = titulo_superior.id_titulo
            """

        #HAGO MI CONEXION PARA EJECUTAR MI QUERY Y DEVUELVE UN DF
        df_directivo=self.conn.execute(query).fetch_df()
        return df_directivo

    def insertar_directivo(self, datos_persona, fk_titulo):
        query_persona = """
            INSERT INTO persona 
            (nombre_persona, apellido_persona, dni_persona, fecha_nac_persona, genero_persona, email_persona, contraseña_persona, fk_direccion)
            -- LOS SIGNOS DE INTERROGACION SON LOS VALORES QUE VOY A INGRESAR
            -- SEGUN LOS ESTABLECI, ES DECIR PRIMERO EL NOMBRE, LUEGO APELLIDO...
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """
        # INSERTAMOS LOS DATOS 
        self.conn.execute(query_persona, (
            datos_persona['nombre'],
            datos_persona['apellido'],
            datos_persona['dni'],
            datos_persona['fecha_nac'],
            datos_persona['genero'],
            datos_persona['email'],
            datos_persona['pass'],
            datos_persona['fk_direccion']
        ))

        #COMO YA INGRESE A MI DIRECTIVO Y SUS VALORES
        #ESTE QUERY IDENTIFICA A ESE DIRECTIVO CON SU MATRICULA 
        query_directivo = """
            INSERT INTO directivo (matricula_directivo)
            VALUES (?)
        """
        self.conn.execute(query_directivo, (datos_persona['matricula'],))

        #ESTE QUERY RELACIONA AL DIRECIVO CON SU TITULO
        query_titulo = """
            INSERT INTO directivo_has_titulo (fk_matricula_directivo, fk_titulo)
            VALUES (?, ?)
        """
        #EJECUTO MI QUERY
        self.conn.execute(query_titulo, (datos_persona['matricula'], fk_titulo))
        #COMPROMETO LA EJECUCION CADA QUE INSERTO DATOS
        self.conn.commit()


    def actualizar_titulo_directivo(self, matricula_directivo, nuevo_fk_titulo):
        #ESTE QUERY ME SIRVE PARA ACTUALIZAR MI TITULO
        #AL QUE LE CORRESPONDA LA MATRICULA QUE LE VOY A INGRESAR
        query = """
        UPDATE directivo_has_titulo
        SET fk_titulo = ?
        WHERE fk_matricula_directivo = ?
        """
        #EJECUTO MI QUERY
        self.conn.execute(query, (nuevo_fk_titulo, matricula_directivo))
        #COMPROMETO LA EJECUCION CADA QUE ACTUALIZO DATOS
        self.conn.commit()

#CREAMOS LA CLASE 'ComponentesDirectivos', PERMITIENDO UTILIZAR 
#SUS METODOS Y ATRIBUTOS 
class ComponentesDirectivos(): 
    def __init__(self):
        self.db = Directivo()

    #ME VA A MOSTRAR UN CUADRO PARA EDITAR 
    @st.dialog('Editar Directivo')
    def formulario_editar_directivo(self,serie_directivo):
        nombre_directivo=serie_directivo.loc['NOMBRE DIRECTIVO']
        nuevo_nombre_directivo=st.text_input('Ingrese el nuevo nombre directivo: ', value=nombre_directivo,max_chars=40)
        if st.button('Guardar Cambios'):
            matricula_directivo=str(serie_directivo.loc['MATRICULA'])
            #HAGO USO DEL METODO DE LA CLASE INSTANCIADA
            self.db.actualizar_directivo(nuevo_nombre_directivo,matricula_directivo)
            #ME MUESTRA UN MENSAJE DE EXITO
            st.success('Datos ingresados correctamente')
            #TIEMPO EN EL QUE APARECERA EL MENSAJE DE GUARDADO
            time.sleep(1.5)
            #SE ACTUALIZAN DATOS
            st.rerun()

    def visualizar_directivo(self):
        #GENERO UN DF, LLAMANDO A SELF QUE
        #NOS PERMITE UTILIZAR EL METODO  OBTENER_DIRECTIVOS
        df_directivos=self.db.obtener_directivo()
        #SI MI DF ESTA VACIO ME MUESTRA UN MENSAJE
        if df_directivos.empty:
            st.warning("No hay directivos registrados")
        else:
            dic_seleccion= st.dataframe(df_directivos,
                                        height=300,
                                        use_container_width=True,
                                        selection_mode="single-row",
                                        on_select="rerun",
                                        hide_index=True)
            #VOY FILTRANDO EL DICCIONARIO DE SELECCION
            #PARA OBTENER EL INDICE DE LA POSICION 0
            indice_seleccionado=dic_seleccion['selection']['rows'][0] if dic_seleccion['selection']['rows']else -1
            #CUANDO YA TENEMOS SELECCIONADO ALGUN CAMPO(INDICE) 
            if indice_seleccionado >-1: 
                if st.button('Editar'):
                    #LOCALIZO EL DIRECTIVO A TRAVEZ DE ESE INDICE SELECCIONADO
                    serie_directivo=df_directivos.loc[indice_seleccionado]
                    #EL FORMULARIO ME RECUPERA EL TITULO DONDE VOY A PODER CAMBIARLO
                    #PERO VA A PERMANECER CON LA MISMA MATRICULA
                    self.formulario_editar_directivo(serie_directivo)

    def formulario_ingresar_directivo(self):

        #CREAMOS UN FORMULARIO
        with st.form("formulario directivo", clear_on_submit=True):
            with st.container(height=840, border = False ):
                st.write ("Regristrar nuevo directivo")

                #SELECTBOX, TEXT_INPUT, NUMBER_INPUT, DATE_INPUT
                #SON LOS CAMPOS EN LOS QUE VOY A INGRESAR LOS DATOS
                matricula=st.text_input("Matricula: ", max_chars=45)
                nombre = st.text_input("Nombre:", max_chars=45)
                apellido = st.text_input("Apellido:", max_chars=45)
                dni = st.text_input("DNI:", max_chars=8)
                fecha_nac = st.date_input("Fecha de nacimiento: ")
                genero = st.selectbox("Género:", ["M", "F", "Otro"])
                email = st.text_input("Email:")
                passw = st.text_input("Contraseña:", type="password")
                fk_direccion = st.number_input("ID Dirección:", min_value=1, step=1)

                #ME MUESTRA UN BOTON PARA REGISTRAR
                if st.form_submit_button("Registrar Directivo"):
                    if matricula and nombre:
                        #USANDO EL SELF.DB LOS CAMPOS COMPLETADOS SE VAN A GUARDAR EN LA BD 
                        self.db.insertar_directivo(matricula, nombre, apellido, dni, fecha_nac, genero, email, passw, fk_direccion)
                        
                        #MENSAJE DE EXITO
                        st.success(f"El directivo {nombre} fue registrado exitosamente.")

                        #TIEMPO EN EL QUE APARECERA MI MENSAJE
                        time.sleep(2.5)
                        st.rerun()


def main_directivo():
    st.title("Gestión de Directivos")

    objeto_directivo = ComponentesDirectivos()

    st.subheader("Agregar Directivo")
    objeto_directivo.formulario_ingresar_directivo()

    st.subheader("Visualizar Directivos")
    objeto_directivo.visualizar_directivo()

if __name__ == "__main__":
    main_directivo()

