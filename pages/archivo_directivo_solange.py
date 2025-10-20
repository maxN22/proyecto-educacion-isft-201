import pandas as pd
import duckdb
import streamlit as st #componentes graficos que vamos a utilizar en el navegador
import time
import datetime
import os

#tabla persona -> ingresar y visualizar
from pages.archivo_persona import Persona
from ubicaciones.archivo_pais import Pais
from ubicaciones.archivo_provincia import Provincia
from ubicaciones.archivo_ciudad import Ciudad
from ubicaciones.archivo_calle import Calle
from ubicaciones.archivo_direccion import Direccion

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
        

    def insertar_directivo(self, nombre_persona, apellido_persona, dni_persona,
                        fecha_nac_persona, genero_persona, email_persona,
                        contraseña_persona, fk_direccion,
                        matricula_directivo, fk_titulo, fk_rol):  
            query_persona = """
                INSERT INTO persona 
                (nombre_persona, apellido_persona, dni_persona, fecha_nac_persona, 
                genero_persona, email_persona, contraseña_persona, fk_direccion)
                VALUES ( ? , ? , ? , ? , ? , ? , ? , ? ) 
            """
            self.conn.execute(query_persona, (
                nombre_persona,
                apellido_persona,
                dni_persona,
                fecha_nac_persona,
                genero_persona,
                email_persona,
                contraseña_persona,
                fk_direccion,
                #matricula_directivo,
                #fk_titulo,
                #fk_rol

            ))

            #HAGO UNA COSULTA EN LA COLUMNA MATRICULA DE LA TABLA DIRECTIVO 
            query_directivo = """
                INSERT INTO directivo (matricula_directivo)
                VALUES (?)
            """
            #EJECUTO LA CONSULTA
            self.conn.execute(query_directivo, (matricula_directivo,))

            # INSERTO LA RELACION ENTRE EL TITULO Y DIRECTIVO
            query_titulo = """
                INSERT INTO directivo_has_titulo (fk_matricula_directivo, fk_titulo)
                VALUES (?, ?)
            """
            self.conn.execute(query_titulo, (matricula_directivo, fk_titulo))

            #INSERTO RELACION ENTRE MATRICULA PERSONA Y ROL
            query_rol = """
            INSERT INTO persona_has_rol (fk_matricula_persona, fk_rol) VALUES (?, ?)
            """
            self.conn.execute(query_rol, (matricula_directivo, fk_rol))

            #COMPROMETO LA EJECUCION PARA INSERTAR LOS DATOS
            self.conn.commit()


    def obtener_directivo(self):
        query = """
        -- RENOMBRO LAS COLUMNAS
        -- CON EL AS, OSEA LE PONEMOS UN ALIAS
        
        SELECT 
        -- SELECCIONO MI TABLA
        -- DIRECTIVO OBTENEMOS LA MATRICULA 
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
            titulo_superior.nombre_titulo as'TITULO',
            rol.nombre_rol AS 'ROL'
            

        FROM persona
            -- UNO MIS TABLAS Y USO EL ID
            -- Siempre unimos el id de la tabla de mayor jerarquía con la fk de la tabla de menor jerarquía
            JOIN directivo ON persona.matricula_persona = directivo.matricula_directivo
            JOIN direccion ON persona.fk_direccion=direccion.id_direccion
            JOIN calle ON direccion.fk_calle=calle.id_calle
            JOIN ciudad_municipio ON calle.fk_ciudad=ciudad_municipio.id_ciudad
            JOIN provincia_estado ON ciudad_municipio.fk_provincia=provincia_estado.id_provincia
            JOIN pais ON provincia_estado.fk_pais=pais.id_pais
            JOIN directivo_has_titulo ON directivo.matricula_directivo=directivo_has_titulo.fk_matricula_directivo
            JOIN titulo_superior ON directivo_has_titulo.fk_titulo = titulo_superior.id_titulo
            JOIN persona_has_rol ON persona.matricula_persona = persona_has_rol.fk_matricula_persona
            JOIN rol ON persona_has_rol.fk_rol = rol.id_rol
            """

        #HAGO MI CONEXION PARA EJECUTAR MI QUERY Y DEVUELVE UN DF
        df_directivo=self.conn.execute(query).fetch_df()
        return df_directivo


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
        
        #Generar la base de datos para conectarnos con el país
        self.db_pais  = Pais()
        self.db_provincia = Provincia()
        self.db_ciudad = Ciudad()
        self.db_direccion = Direccion()

        self.db = Directivo()

    #ME VA A MOSTRAR UN CUADRO EMERGENTE PARA EDITAR 
    @st.dialog('Editar Directivo')
    def formulario_editar_directivo(self,serie_directivo):

        #LOCALIZO EL VALOR DE LA SERIE QUE QUIERO EDITAR
        nombre_directivo=serie_directivo.loc['NOMBRE DIRECTIVO']

        nuevo_nombre_directivo=st.text_input('Ingrese el nuevo nombre directivo: ', value=nombre_directivo,max_chars=40)


        apellido_directivo=serie_directivo.loc['APELLIDO DIRECTIVO']

        nuevo_apellido_directivo=st.text_input('Ingrese el nuevo apellido directivo: ', value=apellido_directivo,max_chars=40)


        dni_directivo=serie_directivo.loc['DNI DIRECTIVO']

        nuevo_dni_directivo=st.text_input('Ingrese el nuevo dni directivo: ', value=dni_directivo,max_chars=40)


        email_directivo=serie_directivo.loc['EMAIL DIRECTIVO']

        nuevo_email_directivo=st.text_input('Ingrese el nuevo email directivo: ', value=email_directivo,max_chars=40)

        self.db
        #BOTON
        if st.button('Guardar Cambios'):

            #LOCALIZO MI MATRICULA A TRAVES DE MI SERIE 
            matricula_directivo=str(serie_directivo.loc['MATRICULA'])

            #HAGO USO DEL METODO DE LA CLASE INSTANCIADA
            self.db.actualizar_directivo(nuevo_nombre_directivo,nuevo_apellido_directivo,nuevo_dni_directivo,nuevo_email_directivo,matricula_directivo)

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
                                        height=300,#ALTURA
                                        use_container_width=True,#ANCHO DE MI TABLA
                                        selection_mode="single-row",#PERMITE QUE SE SELECCIONE UN DIRECTIVO
                                        on_select="rerun",#SELECCIONAR OPCION
                                        hide_index=True)#OCULTA MI INDICE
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
        #Eliminamos st.form y dejamos st.container
        with st.container(border = True):
            st.write ("Regristrar nuevo directivo")

            #SELECTBOX, TEXT_INPUT, NUMBER_INPUT, DATE_INPUT
            #SON LOS CAMPOS EN LOS QUE VOY A INGRESAR LOS DATOS
            matricula=st.text_input("Matricula: ", max_chars=45)
            nombre = st.text_input("Nombre: ", max_chars=45)
            apellido = st.text_input("Apellido: ", max_chars=45)
            dni = st.text_input("DNI:", max_chars=8)
            fecha_nac = st.date_input("Fecha de nacimiento:",
                                    min_value=datetime.date(1900, 1, 1),
                                    max_value=datetime.date.today())
            genero = st.selectbox("Género: ", ["M", "F", "O"])
            email = st.text_input("Email: ")
            contra = st.text_input("Contraseña: ", type="password")
            confirmar_contra = st.text_input("Confirmar contraseña: ", type="password")
            fk_direccion = st.text_input("Dirección:", max_chars=45)
            titulo=st.text_input("Titulo:", max_chars=45)
            rol = st.selectbox("Cargo de directivo:", ["Director", "Regente", "Preceptor"])
            
            #Generamos el DataFrame de País
            df_pais = self.db_pais.obtener_paises()
            
            diccionario_pais = dict(zip(df_pais['Nombre'],df_pais['ID País']))
            
            # Imprimimos el diccionario de País (Solo como prueba para ver si carga los datos)
            # st.write(diccionario_pais)

            #Generamos la lista de países
            lista_pais = list(diccionario_pais.keys())

            #Seleccionamos el país llenando las posibles opciones con la lista de países
            pais_seleccionado = st.selectbox('Seleccionar País: ', lista_pais)
            
            #Creamos el id_pais llamando al diccionario_pais y obteniendo el valor a partir de la clave pais_seleccionado
            id_pais = diccionario_pais[pais_seleccionado] 
            
            #Imprimimos el ID PAIS (Solamente como priueba)
            # st.write(id_pais)
            df_provincia = self.db_provincia.obtener_provincias_por_pais(id_pais)

            #Imprimimos el DataFrame de Provincia (Solamente como prueba)
            st.write(df_provincia)

            #Generamos el diccionario de provincias
            diccionario_provincias = dict(zip(df_provincia['Provincia'], df_provincia['ID Provincia']))

            #Generamos una lista de provincias con las claves del diccionari
            lista_provincias = list(diccionario_provincias.keys())

            #Llenamos el selector con las provincias filtradas
            selector_provincia = st.selectbox('Seleccionar Provincia', lista_provincias)

            if st.button('Enviar'):
                st.write('Acá se enviarian los datos')

#DEFINO MI FUNCION
def main_directivo():
    #TITULO
    st.title("Gestión de Directivos")
    
    #CREO MI OBJETO PARA OBTENER METODOS 
    objeto_directivo = ComponentesDirectivos()

    #SUBTITULO
    st.subheader("Agregar Directivo")

    #A TRAVES DE MI OBJETO LLAMO A MI FORMULARIO
    objeto_directivo.formulario_ingresar_directivo()

    #SUBTITULO
    st.subheader("Visualizar Directivos")

    #A TRAVES DE MI OBJETO LLAMO A MI METODO
    objeto_directivo.visualizar_directivo()


if __name__ == "__main__":
    main_directivo()

