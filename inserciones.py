import duckdb

con = duckdb.connect(database="repositorio/db_educacion.duckdb")


con.execute("""
INSERT INTO pais (nombre_pais) VALUES ('Argentina');

INSERT INTO provincia_estado (nombre_provincia, fk_pais) VALUES ('Buenos Aires', 1);

INSERT INTO ciudad_municipio (nombre_ciudad, fk_provincia) VALUES ('La Plata', 1);

INSERT INTO calle (nombre_calle, fk_ciudad) VALUES ('Calle 50', 1);

INSERT INTO direccion (numero_direccion, departamento, fk_calle)
VALUES (1234, 'A', 1);

INSERT INTO persona (matricula_persona, nombre_persona, apellido_persona, dni_persona,
                     fecha_nac_persona, genero_persona, email_persona, contraseña_persona, fk_direccion)
VALUES ('P001', 'Juan', 'Pérez', 12345678, '1980-05-10', 'M', 'juanperez@asasas.com', 'clave123', 1),
       ('P002', 'María', 'Gómez', 23456789, '1985-08-15', 'F', 'mariagomez@asasasa.com', 'clave456', 1);

INSERT INTO disciplina (nombre_disciplina) VALUES ('Informática');

INSERT INTO carrera (nombre_carrera, fk_disciplina)
VALUES ('Ingeniería en Sistemas', 1);

INSERT INTO titulo_superior (nombre_titulo) VALUES ('Doctorado en Matemática'), ('Licenciatura en Física');

INSERT INTO catedra (nombre_catedra, fk_carrera)
VALUES ('Algoritmos I', 1), ('Bases de Datos', 1);
""")
