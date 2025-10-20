import duckdb
import pandas as pd
import streamlit as st
import os
from pages.ubicaciones.archivo_pais import Pais
import time



# CREATE TABLE IF NOT EXISTS alumno (
#     matricula_alumno VARCHAR(45) PRIMARY KEY,
#     fk_titulo_secundario INTEGER NOT NULL,
#     FOREIGN KEY (matricula_alumno) REFERENCES persona(matricula_persona),
#     FOREIGN KEY (fk_titulo_secundario) REFERENCES titulo_secundario(id_titulo_secundario)
# );


# SELECT
#            provincia_estado.id_provincia as 'ID Provincia', 
#            provincia_estado.nombre_provincia as 'Provincia',
#            pais.nombre_pais as 'País'
#            FROM provincia_estado
#            JOIN pais ON  provincia_estado.fk_pais = pais.id_pais

# CREATE TABLE IF NOT EXISTS persona (
#     matricula_persona VARCHAR(45) PRIMARY KEY,
#     nombre_persona VARCHAR(45) NOT NULL,
#     apellido_persona VARCHAR(45) NOT NULL,
#     dni_persona INTEGER NOT NULL,
#     fecha_nac_persona DATE NOT NULL,
#     genero_persona VARCHAR(1) NOT NULL CHECK genero_persona IN ('M','F','O')),
#     email_persona VARCHAR(60),
#     contraseña_persona VARCHAR(70),
#     fk_direccion INTEGER NOT NULL,
#     FOREIGN KEY (fk_direccion) REFERENCES direccion(id_direccion)
# );


class Alumno:
    def __init__(self, ruta_db ='repositorio/db_educacion.duckdb'):
        self.ruta_db = ruta_db
        self.conn = duckdb.connect(database = self.ruta_db)

    def obtener_alumnos(self):
        query = """
        SELECT
            alumno.matricula_alumno as 'Matricula',
            persona.nombre_persona as 'Nombre',
            persona.apellido_persona as 'Apellido',
            persona.dni_persona as 'DNI',
            persona.fecha_nac_persona as 'Fecha de Nacimiento',
            persona.genero_persona as 'Genero',
            persona.email_persona as 'Correo Electrónico',
            persona.contraseña_persona as 'Contraseña',
            direccion.numero_direccion as 'Direccion',
            direccion.departamento as 'Depto',
            calle.nombre_calle as 'Calle',
            ciudad_municipio.nombre_ciudad as 'Ciudad',
            provincia_estado.nombre_provincia as 'Provincia',
            pais.nombre_pais as 'Pais'

            FROM
                alumno
            JOIN
                persona ON alumno.matricula_alumno = persona.matricula_persona
            JOIN
                direccion ON persona.fk_direccion = direccion.id_direccion
            JOIN
                calle ON direccion.fk_calle = calle.id_calle
            JOIN
                ciudad_municipio ON calle.fk_ciudad = ciudad_municipio.id_ciudad
            JOIN
                provincia_estado ON ciudad_municipio.fk_provincia = provincia_estado.id_provincia
            JOIN
                pais ON provincia_estado.fk_pais = pais.id_pais
        """
        df_alumnos = self.conn.execute(query).fetchdf()
        return df_alumnos

objeto_alumno = Alumno()
print(objeto_alumno.obtener_alumnos())

    # def insertar_provincia(self, nombre_provincia, clave_pais):
    #     query = "Insert into provincia_estado (nombre_provincia, fk_pais) values (?,?)"
    #     self.conn.execute(query,(nombre_provincia, clave_pais))
    #     self.conn.commit()
    
    # def actualizar_provincia(self, nom_provincia, id_provincia, id_pais):
    #     query = "UPDATE provincia_estado SET nombre_provincia = ?, fk_pais = ?  WHERE id_provincia = ?"
    #     self.conn.execute(query, (nom_provincia, id_pais, id_provincia))
    #     self.conn.commit()
