# Documentación Técnica del Proyecto (versión detallada)

> Proyecto educativo con base de datos DuckDB y front-end en Streamlit para gestionar países, provincias/estados, personas y alumnos. Incluye ejemplos didácticos de Python (diccionarios, zip, DataFrames).

---

## 1) Stack y dependencias

**Runtime**: Python 3.10+ (recomendado)  
**DB**: DuckDB (archivo local)  
**UI**: Streamlit

**Requerimientos de `requirements.txt`:**
- streamlit
- pyarrow
- reportlab
- python-dotenv
- pillow


---

## 2) Estructura general

- `crear_base_de_datos.py`: Crea secuencias y tablas en DuckDB.
- `archivo_pais.py`: CRUD de países + interfaz Streamlit (búsqueda, edición, alta).
- `archivo_provincia.py`: CRUD de provincias/estados + interfaz Streamlit, con selector de país.
- `archivo_alumno.py`: Consulta de alumnos uniendo múltiples tablas relacionadas.
- Ejemplos didácticos:
  - `uso_zip.py`: iteración paralela con `zip`.
  - `diccionario_básico.py`: acceso a valores en un `dict`.
  - `ejemplo_df_serie.py`: DataFrame con notas + selección por índice.

> **Sugerencia de orden de ejecución**: 1) `crear_base_de_datos.py` → 2) `archivo_pais.py` → 3) `archivo_provincia.py` → 4) `archivo_alumno.py`.

---

## 3) Configuración del entorno

### 3.1 Creación del venv e instalación de dependencias
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scriptsctivate
pip install -r requirements.txt
pip install duckdb pandas   # si no están incluidos
```

### 3.2 Ruta del archivo de base de datos
- `crear_base_de_datos.py` crea `db_educacion.duckdb` en el directorio actual.
- Los módulos de Streamlit usan `repositorio/db_educacion.duckdb`.

**Unificar** con `.env` (opcional):
```ini
# .env
DB_PATH=repositorio/db_educacion.duckdb
```
Y en el código:
```python
from dotenv import load_dotenv
import os
load_dotenv()
ruta_db = os.getenv("DB_PATH", "db_educacion.duckdb")
```

---

## 4) Esquema de Base de Datos

### 4.1 Secuencias
- `sec_pais`
- `sec_provincia`
- `sec_ciudad`
- `sec_calle`
- `sec_direccion`
- `sec_rol`
- `sec_titulo_superior`
- `sec_disciplina`
- `sec_carrera`
- `sec_catedra`
- `sec_titulo_secundario`
- `sec_categoria_nota`
- `sec_calificacion`


### 4.3 Definiciones de tablas (detallado)
### pais
**Columnas**:
- `id_pais INTEGER DEFAULT nextval('sec_pais') PRIMARY KEY`
- `nombre_pais VARCHAR(50) NOT NULL`

### provincia_estado
**Columnas**:
- `id_provincia INTEGER DEFAULT nextval('sec_provincia')  PRIMARY KEY`
- `nombre_provincia VARCHAR(50) NOT NULL`
- `fk_pais INTEGER NOT NULL`
**Foreign Keys**:
- `FOREIGN KEY (fk_pais) REFERENCES pais(id_pais)`

### ciudad_municipio
**Columnas**:
- `id_ciudad INTEGER DEFAULT nextval('sec_ciudad') PRIMARY KEY`
- `nombre_ciudad VARCHAR(55) NOT NULL`
- `fk_provincia INTEGER NOT NULL`
**Foreign Keys**:
- `FOREIGN KEY (fk_provincia) REFERENCES provincia_estado(id_provincia)`

### calle
**Columnas**:
- `id_calle BIGINT DEFAULT nextval('sec_calle') PRIMARY KEY`
- `nombre_calle VARCHAR(55) NOT NULL`
- `fk_ciudad INTEGER NOT NULL`
**Foreign Keys**:
- `FOREIGN KEY (fk_ciudad) REFERENCES ciudad_municipio(id_ciudad)`

### direccion
**Columnas**:
- `id_direccion INTEGER DEFAULT nextval('sec_direccion') PRIMARY KEY`
- `numero_direccion INTEGER NOT NULL`
- `departamento VARCHAR(6)`
- `fk_calle BIGINT NOT NULL`
**Foreign Keys**:
- `FOREIGN KEY (fk_calle) REFERENCES calle(id_calle)`

### persona
**Columnas**:
- `matricula_persona VARCHAR(45) PRIMARY KEY`
- `nombre_persona VARCHAR(45) NOT NULL`
- `apellido_persona VARCHAR(45) NOT NULL`
- `dni_persona INTEGER NOT NULL`
- `fecha_nac_persona DATE NOT NULL`
- `genero_persona VARCHAR(1) NOT NULL CHECK genero_persona IN ('M','F','O'))`
- `email_persona VARCHAR(60)`
- `contraseña_persona VARCHAR(70)`
- `fk_direccion INTEGER NOT NULL`
**Foreign Keys**:
- `FOREIGN KEY (fk_direccion) REFERENCES direccion(id_direccion)`

### rol
**Columnas**:
- `id_rol INTEGER DEFAULT nextval('sec_rol') PRIMARY KEY`
- `nombre_rol VARCHAR(45) NOT NULL`

### persona_has_rol
**Columnas**:
- `fk_matricula_persona VARCHAR(45) NOT NULL`
- `fk_rol INTEGER NOT NULL`
**Primary Keys / Constraints**:
- `PRIMARY KEY (fk_matricula_persona, fk_rol)`
**Foreign Keys**:
- `FOREIGN KEY (fk_matricula_persona) REFERENCES persona(matricula_persona)`
- `FOREIGN KEY (fk_rol) REFERENCES rol(id_rol)`

### profesor
**Columnas**:
- `matricula_persona VARCHAR(45) PRIMARY KEY`
- `fecha_ingreso_profesor DATE NOT NULL`
**Foreign Keys**:
- `FOREIGN KEY (matricula_persona) REFERENCES persona(matricula_persona)`

### titulo_superior
**Columnas**:
- `id_titulo INTEGER DEFAULT nextval('sec_titulo_superior') PRIMARY KEY`
- `nombre_titulo VARCHAR(45) NOT NULL`

### profesor_has_titulo
**Columnas**:
- `fk_matricula_profesor VARCHAR(45) NOT NULL`
- `fk_titulo INTEGER NOT NULL`
**Primary Keys / Constraints**:
- `PRIMARY KEY (fk_matricula_profesor, fk_titulo)`
**Foreign Keys**:
- `FOREIGN KEY (fk_matricula_profesor) REFERENCES profesor(matricula_persona)`
- `FOREIGN KEY (fk_titulo) REFERENCES titulo_superior(id_titulo)`

### disciplina
**Columnas**:
- `id_disciplina INTEGER DEFAULT nextval('sec_disciplina') PRIMARY KEY`
- `nombre_disciplina VARCHAR(45) NOT NULL`

### carrera
**Columnas**:
- `id_carrera INTEGER DEFAULT nextval('sec_carrera') PRIMARY KEY`
- `nombre_carrera VARCHAR(45) NOT NULL`
- `fk_disciplina INTEGER NOT NULL`
**Foreign Keys**:
- `FOREIGN KEY (fk_disciplina) REFERENCES disciplina(id_disciplina)`

### catedra
**Columnas**:
- `id_catedra INTEGER DEFAULT nextval('sec_catedra') PRIMARY KEY`
- `nombre_catedra VARCHAR(45) NOT NULL`
- `fk_carrera INTEGER NOT NULL`
**Foreign Keys**:
- `FOREIGN KEY (fk_carrera) REFERENCES carrera(id_carrera)`

### profesor_has_catedra
**Columnas**:
- `fk_profesor VARCHAR(45) NOT NULL`
- `fk_catedra INTEGER NOT NULL`
**Primary Keys / Constraints**:
- `PRIMARY KEY (fk_profesor, fk_catedra)`
**Foreign Keys**:
- `FOREIGN KEY (fk_profesor) REFERENCES profesor(matricula_persona)`
- `FOREIGN KEY (fk_catedra) REFERENCES catedra(id_catedra)`

### titulo_secundario
**Columnas**:
- `id_titulo_secundario INTEGER DEFAULT nextval('sec_titulo_secundario') PRIMARY KEY`
- `nombre_titulo_secundario VARCHAR(65) NOT NULL`

### alumno
**Columnas**:
- `matricula_alumno VARCHAR(45) PRIMARY KEY`
- `fk_titulo_secundario INTEGER NOT NULL`
**Foreign Keys**:
- `FOREIGN KEY (matricula_alumno) REFERENCES persona(matricula_persona)`
- `FOREIGN KEY (fk_titulo_secundario) REFERENCES titulo_secundario(id_titulo_secundario)`

### alumno_has_catedra
**Columnas**:
- `fk_catedra INTEGER NOT NULL`
- `fk_alumno VARCHAR(45) NOT NULL`
**Primary Keys / Constraints**:
- `PRIMARY KEY (fk_catedra, fk_alumno)`
**Foreign Keys**:
- `FOREIGN KEY (fk_catedra) REFERENCES catedra(id_catedra)`
- `FOREIGN KEY (fk_alumno) REFERENCES alumno(matricula_alumno)`

### categoria_calificacion
**Columnas**:
- `id_categoria INTEGER DEFAULT nextval('sec_categoria_nota') PRIMARY KEY`
- `nombre_categoria VARCHAR(60)`

### directivo
**Columnas**:
- `matricula_directivo VARCHAR(45) PRIMARY KEY`
**Foreign Keys**:
- `FOREIGN KEY (matricula_directivo) REFERENCES persona(matricula_persona)`

### directivo_has_titulo
**Columnas**:
- `fk_matricula_directivo VARCHAR(45) NOT NULL`
- `fk_titulo INTEGER NOT NULL`
**Primary Keys / Constraints**:
- `PRIMARY KEY (fk_matricula_directivo, fk_titulo)`
**Foreign Keys**:
- `FOREIGN KEY (fk_matricula_directivo) REFERENCES directivo(matricula_directivo)`
- `FOREIGN KEY (fk_titulo) REFERENCES titulo_superior(id_titulo)`

### calificacion
**Columnas**:
- `id_calificacion INTEGER DEFAULT nextval('sec_calificacion') PRIMARY KEY`
- `fk_profesor VARCHAR(45) NOT NULL`
- `fk_catedra INTEGER NOT NULL`
- `fk_directivo VARCHAR(45) NOT NULL`
- `fk_alumno VARCHAR(45) NOT NULL`
- `fk_categoria INTEGER NOT NULL`
- `nota_calificacion DOUBLE`
- `descripcion_calificacion TEXT`
**Foreign Keys**:
- `FOREIGN KEY (fk_profesor) REFERENCES profesor(matricula_persona)`
- `FOREIGN KEY (fk_catedra) REFERENCES catedra(id_catedra)`
- `FOREIGN KEY (fk_directivo) REFERENCES directivo(matricula_directivo)`
- `FOREIGN KEY (fk_alumno) REFERENCES alumno(matricula_alumno)`
- `FOREIGN KEY (fk_categoria) REFERENCES categoria_calificacion(id_categoria)`

> **Nota**: En DuckDB, para alias de columnas con espacios o acentos se recomiendan comillas dobles (`AS "Nombre de Columna"`); **no** usar comillas simples (estas definen *literales* de texto).

---

## 5) Módulos y APIs

### 5.1 `crear_base_de_datos.py`
- Abre/crea `db_educacion.duckdb`.
- Ejecuta un `sql_script` con **secuencias** y **tablas**.
- Idempotente: usa `IF NOT EXISTS` para no fallar ante re-ejecuciones.
- **Extensión**: agregar nuevas tablas al bloque; mantener FK consistentes.

**Buenas prácticas**:
- Validar DDL en un ambiente de prueba.
- Versionar cambios de esquema (migraciones).

### 5.2 `archivo_pais.py`
- **Clase `Pais`**: `obtener_paises()`, `insertar_pais(nom_pais)`, `actualizar_pais(nom_pais, id_pais)`.
- **Clase `ComponentesPais`** (Streamlit):
  - Búsqueda por texto.
  - Selección de fila (`st.dataframe` con `selection_mode="single-row"`).
  - Edición en `@st.dialog`.
  - Alta mediante `st.form` y `form_submit_button`.
- `main_paises()` inicia la página con columnas: alta a la izquierda, grilla a la derecha.

**Ejecutar**:
```bash
streamlit run archivo_pais.py
```

### 5.3 `archivo_provincia.py`
- **Clase `Provincia`**: `obtener_provincias()`, `insertar_provincia(nombre_provincia, fk_pais)`, `actualizar_provincia(nom_provincia, id_provincia, id_pais)`.
- **Clase `ComponentesProvincia`**:
  - Grilla con provincias y país asociado (JOIN).
  - Edición vía `@st.dialog`, con `selectbox` poblado desde `Pais`.
  - Alta con `st.form` + `selectbox` de país.
- Usa `st.rerun()` para refrescar tras cambios.

**Ejecutar**:
```bash
streamlit run archivo_provincia.py
```

### 5.4 `archivo_alumno.py`
- **Clase `Alumno`**:
  - `obtener_alumnos()`: SELECT con JOINs sobre `alumno`, `persona`, `direccion`, `calle`, `ciudad_municipio`, `provincia_estado`, `pais`.
  - Retorna un `DataFrame` con datos completos de alumno (matrícula, nombre, apellido, DNI, dirección, ciudad, provincia, país).

**Ejemplo de uso**:
```python
from archivo_alumno import Alumno
al = Alumno()
df = al.obtener_alumnos()
print(df.head())
```

### 5.5 Ejemplos didácticos
- `uso_zip.py`: ilustra `zip(lista_1, lista_2)` e iteración paralela.
- `diccionario_básico.py`: acceso a valores por clave ingresada por teclado.
- `ejemplo_df_serie.py`: creación de `DataFrame`; selección con `df.loc(indice)` (ingresado por usuario).

---

## 6) Flujo de la UI (Streamlit)

1. **Alta**: Formularios (`st.form`) para crear países y provincias.
2. **Listado**: `st.dataframe` con selección de filas para edición rápida.
3. **Edición**: `@st.dialog` muestra formulario modal; al confirmar, actualiza BD y ejecuta `st.rerun()`.
4. **Mensajes**: `st.success`, `st.error`, `st.warning` para feedback.
5. **Búsqueda**: filtro de texto en países; se puede replicar en provincias.

**Sugerencias UX**:
- Deshabilitar botones mientras se procesa (spinner).
- Validaciones de longitud y duplicados.
- Paginación para tablas grandes (AG‑Grid/ st.data_editor).

---

## 7) Seguridad y datos sensibles

- **Contraseñas**: `contraseña_persona` debe ser **hash** (bcrypt/argon2). No guardar texto claro.
- **SQL Injection**: Insert/Update usan parámetros (`?`), correcto.
- **Validación**: Sanitizar entradas (longitud, caracteres permitidos).
- **.env**: No commitear secretos ni rutas sensibles.

---

## 8) Pruebas y calidad

- **Unit tests** con `pytest`:
  - Inserción/actualización de país y provincia (happy path y casos de error).
  - Integración: crear BD en tmpdir, correr consultas y validar FKs.
- **CI básica**: ejecutar `pytest` en cada push.
- **Tipado opcional**: anotar métodos con `-> pd.DataFrame` / `-> None`.

---

## 9) Rendimiento y mantenimiento

- FKs sin índices explícitos (DuckDB maneja bien lecturas; evaluar índices si migra a RDBMS tradicional).
- Evitar `SELECT *` en consultas grandes.
- Reutilizar conexiones o usar `with duckdb.connect(...)` en operaciones puntuales.

---

## 10) Problemas conocidos y soluciones

- Tabla `persona`: paréntesis extra al final del CHECK de `genero_persona`. Usar `CHECK (genero_persona IN ('M','F','O'))`.
- Alias con comillas simples en SQL (archivo_provincia.py). En DuckDB usar sin comillas o comillas dobles: AS "ID Provincia".
- Alias con comillas simples en SQL (archivo_pais.py). Preferir AS "Nombre" o sin comillas.
- Verificar DuckDB Python: suele usarse `fetchdf()` (sin guión bajo).
- Rutas distintas de la BD: `crear_base_de_datos.py` crea `db_educacion.duckdb`, mientras los módulos usan `repositorio/db_educacion.duckdb`. Unificar con .env o constante común.
- La columna `contraseña_persona` guarda contraseñas en texto claro. Usar hash (bcrypt/argon2).
- `from dotenv import load_dotenv` importado pero no usado en `archivo_pais.py`.
- `import os` posiblemente sin uso en archivo_pais.py.
- `import os` posiblemente sin uso en archivo_provincia.py.
- `import os` posiblemente sin uso en archivo_alumno.py.


**Correcciones recomendadas (ejemplos)**:
```sql
-- Alias correctos (DuckDB):
SELECT id_pais AS "ID País", nombre_pais AS "Nombre" FROM pais;
```

```sql
-- CHECK con paréntesis balanceados
genero_persona VARCHAR(1) NOT NULL CHECK (genero_persona IN ('M','F','O'))
```

```python
# DuckDB API
df = conn.execute(query).fetchdf()  # en lugar de fetch_df()
```

---

## 11) Roadmap sugerido

- Semillas de datos (poblado inicial de países/provincias).
- ABM de `persona`, `alumno`, `profesor`, `carrera`, `cátedra`.
- Paginación y ordenamiento avanzado en grillas.
- Exportar/Importar CSV desde la UI.
- Auditoría (created_at, updated_at, usuario).

---

## 12) Apéndice A: Cheatsheet de comandos

```bash
# Crear/activar entorno
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scriptsctivate

# Instalar dependencias
pip install -r requirements.txt
pip install duckdb pandas

# Crear base de datos
python crear_base_de_datos.py

# Ejecutar páginas
streamlit run archivo_pais.py
streamlit run archivo_provincia.py
```

---

## 13) Apéndice B: Estilo y convenciones

- Nombres de columnas: `snake_case` o `nombre_campo` consistente.
- Claves primarias: `id_*` o clave natural documentada.
- FK: prefijo `fk_` + tabla referenciada.
- Longitudes explícitas en `VARCHAR`.
- Mensajes de UI en español claro (rioplatense).

---

## 14) API resumen (extraído automáticamente)

### API País
- **Clase `Pais`**
  - `__init__(self, ruta_db = 'repositorio/db_educacion.duckdb')`
  - `obtener_paises(self)`
  - `insertar_pais(self, nom_pais)`
  - `actualizar_pais(self, nom_pais, id_pais)`
  - `__init__(self)`
  - `formulario_editar_pais(self, serie_pais)`
  - `visualizar_paises(self)`
  - `formulario_ingresar_paises(self)`
  - `main_paises()`

### API Provincia
- **Clase `Provincia`**
  - `__init__(self, ruta_db ='repositorio/db_educacion.duckdb')`
  - `obtener_provincias(self)`
  - `insertar_provincia(self, nombre_provincia, clave_pais)`
  - `actualizar_provincia(self, nom_provincia, id_provincia, id_pais)`
  - `__init__(self)`
  - `editar_provincia(self, nombre_provincia, id_provincia, nombre_pais, diccionario_pais)`
  - `visualizar_provincias(self)`
  - `ingresar_provincias(self)`

### API Alumno
- **Clase `Alumno`**
  - `__init__(self, ruta_db ='repositorio/db_educacion.duckdb')`
  - `obtener_alumnos(self)`

---
---
# Documentación línea por línea (comentada en Markdown)

_Cada línea del código original seguida de su explicación en español._

## archivo_alumno_comentado.py
```
import duckdb
# 👉 L1: Importa la biblioteca estándar o de terceros para usar sus funciones.
import pandas as pd
# 👉 L2: Importa la biblioteca estándar o de terceros para usar sus funciones.
import streamlit as st
# 👉 L3: Importa la biblioteca estándar o de terceros para usar sus funciones.
import os
# 👉 L4: Importa la biblioteca estándar o de terceros para usar sus funciones.
from archivo_pais import Pais
# 👉 L5: Importa símbolos específicos desde un módulo para usarlos directamente.
import time
# 👉 L6: Importa la biblioteca estándar o de terceros para usar sus funciones.

# 👉 L7: Línea en blanco para legibilidad.

# 👉 L8: Línea en blanco para legibilidad.

# 👉 L9: Línea en blanco para legibilidad.
# CREATE TABLE IF NOT EXISTS alumno (
# 👉 L10: Comentario existente en el código, usado para aclaraciones.
#     matricula_alumno VARCHAR(45) PRIMARY KEY,
# 👉 L11: Comentario existente en el código, usado para aclaraciones.
#     fk_titulo_secundario INTEGER NOT NULL,
# 👉 L12: Comentario existente en el código, usado para aclaraciones.
#     FOREIGN KEY (matricula_alumno) REFERENCES persona(matricula_persona),
# 👉 L13: Comentario existente en el código, usado para aclaraciones.
#     FOREIGN KEY (fk_titulo_secundario) REFERENCES titulo_secundario(id_titulo_secundario)
# 👉 L14: Comentario existente en el código, usado para aclaraciones.
# );
# 👉 L15: Comentario existente en el código, usado para aclaraciones.

# 👉 L16: Línea en blanco para legibilidad.

# 👉 L17: Línea en blanco para legibilidad.
# SELECT
# 👉 L18: Comentario existente en el código, usado para aclaraciones.
#            provincia_estado.id_provincia as 'ID Provincia', 
# 👉 L19: Comentario existente en el código, usado para aclaraciones.
#            provincia_estado.nombre_provincia as 'Provincia',
# 👉 L20: Comentario existente en el código, usado para aclaraciones.
#            pais.nombre_pais as 'País'
# 👉 L21: Comentario existente en el código, usado para aclaraciones.
#            FROM provincia_estado
# 👉 L22: Comentario existente en el código, usado para aclaraciones.
#            JOIN pais ON  provincia_estado.fk_pais = pais.id_pais
# 👉 L23: Comentario existente en el código, usado para aclaraciones.

# 👉 L24: Línea en blanco para legibilidad.
# CREATE TABLE IF NOT EXISTS persona (
# 👉 L25: Comentario existente en el código, usado para aclaraciones.
#     matricula_persona VARCHAR(45) PRIMARY KEY,
# 👉 L26: Comentario existente en el código, usado para aclaraciones.
#     nombre_persona VARCHAR(45) NOT NULL,
# 👉 L27: Comentario existente en el código, usado para aclaraciones.
#     apellido_persona VARCHAR(45) NOT NULL,
# 👉 L28: Comentario existente en el código, usado para aclaraciones.
#     dni_persona INTEGER NOT NULL,
# 👉 L29: Comentario existente en el código, usado para aclaraciones.
#     fecha_nac_persona DATE NOT NULL,
# 👉 L30: Comentario existente en el código, usado para aclaraciones.
#     genero_persona VARCHAR(1) NOT NULL CHECK genero_persona IN ('M','F','O')),
# 👉 L31: Comentario existente en el código, usado para aclaraciones.
#     email_persona VARCHAR(60),
# 👉 L32: Comentario existente en el código, usado para aclaraciones.
#     contraseña_persona VARCHAR(70),
# 👉 L33: Comentario existente en el código, usado para aclaraciones.
#     fk_direccion INTEGER NOT NULL,
# 👉 L34: Comentario existente en el código, usado para aclaraciones.
#     FOREIGN KEY (fk_direccion) REFERENCES direccion(id_direccion)
# 👉 L35: Comentario existente en el código, usado para aclaraciones.
# );
# 👉 L36: Comentario existente en el código, usado para aclaraciones.

# 👉 L37: Línea en blanco para legibilidad.

# 👉 L38: Línea en blanco para legibilidad.
class Alumno:
# 👉 L39: Declara una clase (plantilla de objetos) con sus atributos y métodos.
    def __init__(self, ruta_db ='repositorio/db_educacion.duckdb'):
# 👉 L40: Define una función o método con parámetros opcionales.
        self.ruta_db = ruta_db
# 👉 L41: Inicializa un atributo de instancia en el objeto actual (self).
        self.conn = duckdb.connect(database = self.ruta_db)
# 👉 L42: Inicializa un atributo de instancia en el objeto actual (self).

# 👉 L43: Línea en blanco para legibilidad.
    def obtener_alumnos(self):
# 👉 L44: Define una función o método con parámetros opcionales.
        query = """
# 👉 L45: Define una cadena SQL (consulta o instrucción).
        SELECT
# 👉 L46: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
            alumno.matricula_alumno as 'Matricula',
# 👉 L47: Separador de ítems (la línea termina en coma para continuar la definición).
            persona.nombre_persona as 'Nombre',
# 👉 L48: Separador de ítems (la línea termina en coma para continuar la definición).
            persona.apellido_persona as 'Apellido',
# 👉 L49: Separador de ítems (la línea termina en coma para continuar la definición).
            persona.dni_persona as 'DNI',
# 👉 L50: Separador de ítems (la línea termina en coma para continuar la definición).
            persona.fecha_nac_persona as 'Fecha de Nacimiento',
# 👉 L51: Separador de ítems (la línea termina en coma para continuar la definición).
            persona.genero_persona as 'Genero',
# 👉 L52: Separador de ítems (la línea termina en coma para continuar la definición).
            persona.email_persona as 'Correo Electrónico',
# 👉 L53: Separador de ítems (la línea termina en coma para continuar la definición).
            persona.contraseña_persona as 'Contraseña',
# 👉 L54: Separador de ítems (la línea termina en coma para continuar la definición).
            direccion.numero_direccion as 'Direccion',
# 👉 L55: Separador de ítems (la línea termina en coma para continuar la definición).
            direccion.departamento as 'Depto',
# 👉 L56: Separador de ítems (la línea termina en coma para continuar la definición).
            calle.nombre_calle as 'Calle',
# 👉 L57: Separador de ítems (la línea termina en coma para continuar la definición).
            ciudad_municipio.nombre_ciudad as 'Ciudad',
# 👉 L58: Separador de ítems (la línea termina en coma para continuar la definición).
            provincia_estado.nombre_provincia as 'Provincia',
# 👉 L59: Separador de ítems (la línea termina en coma para continuar la definición).
            pais.nombre_pais as 'Pais'
# 👉 L60: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).

# 👉 L61: Línea en blanco para legibilidad.
            FROM
# 👉 L62: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                alumno
# 👉 L63: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
            JOIN
# 👉 L64: Unión (JOIN) entre tablas para combinar filas relacionadas por claves.
                persona ON alumno.matricula_alumno = persona.matricula_persona
# 👉 L65: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
            JOIN
# 👉 L66: Unión (JOIN) entre tablas para combinar filas relacionadas por claves.
                direccion ON persona.fk_direccion = direccion.id_direccion
# 👉 L67: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
            JOIN
# 👉 L68: Unión (JOIN) entre tablas para combinar filas relacionadas por claves.
                calle ON direccion.fk_calle = calle.id_calle
# 👉 L69: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
            JOIN
# 👉 L70: Unión (JOIN) entre tablas para combinar filas relacionadas por claves.
                ciudad_municipio ON calle.fk_ciudad = ciudad_municipio.id_ciudad
# 👉 L71: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
            JOIN
# 👉 L72: Unión (JOIN) entre tablas para combinar filas relacionadas por claves.
                provincia_estado ON ciudad_municipio.fk_provincia = provincia_estado.id_provincia
# 👉 L73: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
            JOIN
# 👉 L74: Unión (JOIN) entre tablas para combinar filas relacionadas por claves.
                pais ON provincia_estado.fk_pais = pais.id_pais
# 👉 L75: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
        """
# 👉 L76: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
        df_alumnos = self.conn.execute(query).fetchdf()
# 👉 L77: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
        return df_alumnos
# 👉 L78: Devuelve el resultado de la función al llamador.

# 👉 L79: Línea en blanco para legibilidad.
objeto_alumno = Alumno()
# 👉 L80: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
print(objeto_alumno.obtener_alumnos())
# 👉 L81: Muestra información por consola (salida estándar).

# 👉 L82: Línea en blanco para legibilidad.
    # def insertar_provincia(self, nombre_provincia, clave_pais):
# 👉 L83: Comentario existente en el código, usado para aclaraciones.
    #     query = "Insert into provincia_estado (nombre_provincia, fk_pais) values (?,?)"
# 👉 L84: Comentario existente en el código, usado para aclaraciones.
    #     self.conn.execute(query,(nombre_provincia, clave_pais))
# 👉 L85: Comentario existente en el código, usado para aclaraciones.
    #     self.conn.commit()
# 👉 L86: Comentario existente en el código, usado para aclaraciones.
    
# 👉 L87: Línea en blanco para legibilidad.
    # def actualizar_provincia(self, nom_provincia, id_provincia, id_pais):
# 👉 L88: Comentario existente en el código, usado para aclaraciones.
    #     query = "UPDATE provincia_estado SET nombre_provincia = ?, fk_pais = ?  WHERE id_provincia = ?"
# 👉 L89: Comentario existente en el código, usado para aclaraciones.
    #     self.conn.execute(query, (nom_provincia, id_pais, id_provincia))
# 👉 L90: Comentario existente en el código, usado para aclaraciones.
    #     self.conn.commit()
# 👉 L91: Comentario existente en el código, usado para aclaraciones.
```

## archivo_pais_comentado.py
```python
import duckdb
# 👉 L1: Importa la biblioteca estándar o de terceros para usar sus funciones.
import pandas as pd
# 👉 L2: Importa la biblioteca estándar o de terceros para usar sus funciones.
import streamlit as st
# 👉 L3: Importa la biblioteca estándar o de terceros para usar sus funciones.
import os
# 👉 L4: Importa la biblioteca estándar o de terceros para usar sus funciones.
from dotenv import load_dotenv
# 👉 L5: Importa símbolos específicos desde un módulo para usarlos directamente.
import time
# 👉 L6: Importa la biblioteca estándar o de terceros para usar sus funciones.

# 👉 L7: Línea en blanco para legibilidad.

# 👉 L8: Línea en blanco para legibilidad.
# Clase para manejar la conexión y operaciones con la tabla 'pais'
# 👉 L9: Comentario existente en el código, usado para aclaraciones.
class Pais:
# 👉 L10: Declara una clase (plantilla de objetos) con sus atributos y métodos.
    def __init__(self, ruta_db = 'repositorio/db_educacion.duckdb'):
# 👉 L11: Define una función o método con parámetros opcionales.
        self.ruta_db = ruta_db
# 👉 L12: Inicializa un atributo de instancia en el objeto actual (self).
        self.conn = duckdb.connect(database = self.ruta_db)
# 👉 L13: Inicializa un atributo de instancia en el objeto actual (self).

# 👉 L14: Línea en blanco para legibilidad.
    def obtener_paises(self):
# 👉 L15: Define una función o método con parámetros opcionales.
        query = "SELECT id_pais as 'ID País', nombre_pais as 'Nombre' FROM pais"
# 👉 L16: Define una cadena SQL (consulta o instrucción).
        df_pais = self.conn.execute(query).fetch_df()
# 👉 L17: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
        return df_pais
# 👉 L18: Devuelve el resultado de la función al llamador.

# 👉 L19: Línea en blanco para legibilidad.
    def insertar_pais(self, nom_pais):
# 👉 L20: Define una función o método con parámetros opcionales.
        query = "INSERT INTO pais (nombre_pais) VALUES (?)"
# 👉 L21: Define una cadena SQL (consulta o instrucción).
        self.conn.execute(query, (nom_pais,))
# 👉 L22: Ejecuta una instrucción/consulta SQL usando la conexión del objeto.
        self.conn.commit()
# 👉 L23: Confirma los cambios realizados en la base de datos (commit).

# 👉 L24: Línea en blanco para legibilidad.
    def actualizar_pais(self, nom_pais, id_pais):
# 👉 L25: Define una función o método con parámetros opcionales.
        query = "UPDATE pais SET nombre_pais = ? WHERE id_pais = ?"
# 👉 L26: Define una cadena SQL (consulta o instrucción).
        self.conn.execute(query, (nom_pais, id_pais))
# 👉 L27: Ejecuta una instrucción/consulta SQL usando la conexión del objeto.
        self.conn.commit()
# 👉 L28: Confirma los cambios realizados en la base de datos (commit).

# 👉 L29: Línea en blanco para legibilidad.

# 👉 L30: Línea en blanco para legibilidad.
class ComponentesPais:
# 👉 L31: Declara una clase (plantilla de objetos) con sus atributos y métodos.
    def __init__(self):
# 👉 L32: Define una función o método con parámetros opcionales.
        self.db = Pais()
# 👉 L33: Inicializa un atributo de instancia en el objeto actual (self).

# 👉 L34: Línea en blanco para legibilidad.
    @st.dialog('Editar País')
# 👉 L35: Decorador de Streamlit para abrir un cuadro de diálogo modal con contenido interactivo.
    def formulario_editar_pais(self, serie_pais):
# 👉 L36: Define una función o método con parámetros opcionales.
        nombre_pais = serie_pais.loc['Nombre']
# 👉 L37: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
        nuevo_nombre_pais = st.text_input('Ingresar nuevo nombre: ', value = nombre_pais, max_chars=45)
# 👉 L38: Definición de columna con su tipo de dato.
        if st.button('Guardar'):
# 👉 L39: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
            if nuevo_nombre_pais:
# 👉 L40: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                id_pais = int(serie_pais.loc['ID País'])
# 👉 L41: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                self.db.actualizar_pais(nuevo_nombre_pais,id_pais)
# 👉 L42: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                st.success('Los datos fueron ingresados correctamente')
# 👉 L43: Llama a un componente de interfaz de Streamlit (entrada, tabla, botones, mensajes, etc.).
                time.sleep(1.5)
# 👉 L44: Pausa la ejecución durante los segundos indicados (espera).
                st.rerun()
# 👉 L45: Llama a un componente de interfaz de Streamlit (entrada, tabla, botones, mensajes, etc.).
            else:
# 👉 L46: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                st.error('Falta el nombre del país')
# 👉 L47: Llama a un componente de interfaz de Streamlit (entrada, tabla, botones, mensajes, etc.).
                time.sleep(1.5)
# 👉 L48: Pausa la ejecución durante los segundos indicados (espera).

# 👉 L49: Línea en blanco para legibilidad.

# 👉 L50: Línea en blanco para legibilidad.
            
# 👉 L51: Línea en blanco para legibilidad.
    def visualizar_paises(self):
# 👉 L52: Define una función o método con parámetros opcionales.
        df_paises = self.db.obtener_paises()
# 👉 L53: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
        if df_paises.empty:
# 👉 L54: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
            st.warning("No hay países registrados en la base de datos.")
# 👉 L55: Llama a un componente de interfaz de Streamlit (entrada, tabla, botones, mensajes, etc.).
        else:
# 👉 L56: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
            busqueda_paises = st.text_input("Ingresar un pais para buscar: ")
# 👉 L57: Definición de columna con su tipo de dato.

# 👉 L58: Línea en blanco para legibilidad.
            df_paises = df_paises[df_paises['Nombre'].str.contains(busqueda_paises,case=False, na=False)]
# 👉 L59: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).

# 👉 L60: Línea en blanco para legibilidad.
            diccionario_seleccion = st.dataframe(df_paises,# Fuente de datos
# 👉 L61: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                                                    height=250,# Largo de la tabla
# 👉 L62: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                                                    use_container_width=True,# Ocupe todo el ancho del contenedor
# 👉 L63: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                                                    selection_mode="single-row",# Especificar si vamos a seleccionar filas o culmnas
# 👉 L64: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                                                    on_select= "rerun",# Cada vez que seleccionemos un registro, se actualiza el buffer de la web
# 👉 L65: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                                                    hide_index = True)# Ocultar los números de índice
# 👉 L66: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
            
# 👉 L67: Línea en blanco para legibilidad.
            indice_seleccionado = diccionario_seleccion['selection']['rows'][0] if diccionario_seleccion['selection']['rows'] else -1
# 👉 L68: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).

# 👉 L69: Línea en blanco para legibilidad.
            if indice_seleccionado > -1:
# 👉 L70: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                if st.button('Editar'):
# 👉 L71: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                    serie_pais_seleccionado = df_paises.loc[indice_seleccionado]
# 👉 L72: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                    self.formulario_editar_pais(serie_pais_seleccionado)
# 👉 L73: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).

# 👉 L74: Línea en blanco para legibilidad.

# 👉 L75: Línea en blanco para legibilidad.
    def formulario_ingresar_paises(self):
# 👉 L76: Define una función o método con parámetros opcionales.
        with st.form("formulario_pais", clear_on_submit = True):
# 👉 L77: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
            with st.container(height= 200, border= False):
# 👉 L78: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                st.write("#### Registrar Nuevo País")
# 👉 L79: Llama a un componente de interfaz de Streamlit (entrada, tabla, botones, mensajes, etc.).
                nombre_pais = st.text_input("Nombre del País: ", max_chars=50)
# 👉 L80: Definición de columna con su tipo de dato.
                if st.form_submit_button("Registrar País"):
# 👉 L81: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                    if nombre_pais:
# 👉 L82: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                        self.db.insertar_pais(nombre_pais)
# 👉 L83: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                        st.success(f"El país {nombre_pais} fue registrado exitosamente. 😎")
# 👉 L84: Llama a un componente de interfaz de Streamlit (entrada, tabla, botones, mensajes, etc.).
                        time.sleep(2.5)
# 👉 L85: Pausa la ejecución durante los segundos indicados (espera).
                        st.rerun()
# 👉 L86: Llama a un componente de interfaz de Streamlit (entrada, tabla, botones, mensajes, etc.).
                        
# 👉 L87: Línea en blanco para legibilidad.
                    else:
# 👉 L88: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                        st.error("Por favor, ingrese un nombre de país válido.")
# 👉 L89: Llama a un componente de interfaz de Streamlit (entrada, tabla, botones, mensajes, etc.).

# 👉 L90: Línea en blanco para legibilidad.
def main_paises():
# 👉 L91: Define una función o método con parámetros opcionales.
    st.set_page_config(
# 👉 L92: Llama a un componente de interfaz de Streamlit (entrada, tabla, botones, mensajes, etc.).
        page_title="Aplicación de Gestión Educativa",
# 👉 L93: Separador de ítems (la línea termina en coma para continuar la definición).
        layout= "wide"
# 👉 L94: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
    )
# 👉 L95: Cierre de paréntesis del bloque (fin de definición).
    objeto_pais = ComponentesPais()
# 👉 L96: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).

# 👉 L97: Línea en blanco para legibilidad.
    columna_agregar_pais, columna_visualizar_pais =  st.columns([1.5,2])
# 👉 L98: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).

# 👉 L99: Línea en blanco para legibilidad.
    with columna_agregar_pais:
# 👉 L100: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
        objeto_pais.formulario_ingresar_paises()
# 👉 L101: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).

# 👉 L102: Línea en blanco para legibilidad.
    with columna_visualizar_pais:
# 👉 L103: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
        objeto_pais.visualizar_paises()
# 👉 L104: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
    
# 👉 L105: Línea en blanco para legibilidad.

# 👉 L106: Línea en blanco para legibilidad.
if __name__ == "__main__":
# 👉 L107: Punto de entrada: ejecuta el bloque solo si el archivo se corre directamente.
    main_paises()
# 👉 L108: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
```

## archivo_provincia_comentado.py
```
import duckdb
# 👉 L1: Importa la biblioteca estándar o de terceros para usar sus funciones.
import pandas as pd
# 👉 L2: Importa la biblioteca estándar o de terceros para usar sus funciones.
import streamlit as st
# 👉 L3: Importa la biblioteca estándar o de terceros para usar sus funciones.
import os
# 👉 L4: Importa la biblioteca estándar o de terceros para usar sus funciones.
from archivo_pais import Pais
# 👉 L5: Importa símbolos específicos desde un módulo para usarlos directamente.
import time
# 👉 L6: Importa la biblioteca estándar o de terceros para usar sus funciones.

# 👉 L7: Línea en blanco para legibilidad.
# Clase para manejar la conexión y operaciones con la tabla 'provincia'
# 👉 L8: Comentario existente en el código, usado para aclaraciones.
# 1 País -> muchas provincias (Agregación)
# 👉 L9: Comentario existente en el código, usado para aclaraciones.
class Provincia:
# 👉 L10: Declara una clase (plantilla de objetos) con sus atributos y métodos.
    def __init__(self, ruta_db ='repositorio/db_educacion.duckdb'):
# 👉 L11: Define una función o método con parámetros opcionales.
        self.ruta_db = ruta_db
# 👉 L12: Inicializa un atributo de instancia en el objeto actual (self).
        self.conn = duckdb.connect(database = self.ruta_db)
# 👉 L13: Inicializa un atributo de instancia en el objeto actual (self).

# 👉 L14: Línea en blanco para legibilidad.
    def obtener_provincias(self):
# 👉 L15: Define una función o método con parámetros opcionales.
        query = """SELECT
# 👉 L16: Define una cadena SQL (consulta o instrucción).
                        provincia_estado.id_provincia as 'ID Provincia', 
# 👉 L17: Separador de ítems (la línea termina en coma para continuar la definición).
                        provincia_estado.nombre_provincia as 'Provincia',
# 👉 L18: Separador de ítems (la línea termina en coma para continuar la definición).
                        pais.nombre_pais as 'País'
# 👉 L19: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                    FROM provincia_estado
# 👉 L20: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                    JOIN pais ON  provincia_estado.fk_pais = pais.id_pais"""
# 👉 L21: Unión (JOIN) entre tablas para combinar filas relacionadas por claves.
        df_provincia = self.conn.execute(query).fetchdf()
# 👉 L22: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
        return df_provincia
# 👉 L23: Devuelve el resultado de la función al llamador.

# 👉 L24: Línea en blanco para legibilidad.
    def insertar_provincia(self, nombre_provincia, clave_pais):
# 👉 L25: Define una función o método con parámetros opcionales.
        query = "Insert into provincia_estado (nombre_provincia, fk_pais) values (?,?)"
# 👉 L26: Define una cadena SQL (consulta o instrucción).
        self.conn.execute(query,(nombre_provincia, clave_pais))
# 👉 L27: Ejecuta una instrucción/consulta SQL usando la conexión del objeto.
        self.conn.commit()
# 👉 L28: Confirma los cambios realizados en la base de datos (commit).
    
# 👉 L29: Línea en blanco para legibilidad.
    def actualizar_provincia(self, nom_provincia, id_provincia, id_pais):
# 👉 L30: Define una función o método con parámetros opcionales.
        query = "UPDATE provincia_estado SET nombre_provincia = ?, fk_pais = ?  WHERE id_provincia = ?"
# 👉 L31: Define una cadena SQL (consulta o instrucción).
        self.conn.execute(query, (nom_provincia, id_pais, id_provincia))
# 👉 L32: Ejecuta una instrucción/consulta SQL usando la conexión del objeto.
        self.conn.commit()
# 👉 L33: Confirma los cambios realizados en la base de datos (commit).

# 👉 L34: Línea en blanco para legibilidad.

# 👉 L35: Línea en blanco para legibilidad.
class ComponentesProvincia():
# 👉 L36: Declara una clase (plantilla de objetos) con sus atributos y métodos.
    def __init__(self):
# 👉 L37: Define una función o método con parámetros opcionales.
        self.db_provincia = Provincia()
# 👉 L38: Inicializa un atributo de instancia en el objeto actual (self).
        self.db_pais = Pais()
# 👉 L39: Inicializa un atributo de instancia en el objeto actual (self).

# 👉 L40: Línea en blanco para legibilidad.
    @st.dialog('Editar Provincia')
# 👉 L41: Decorador de Streamlit para abrir un cuadro de diálogo modal con contenido interactivo.
    def editar_provincia(self, nombre_provincia, id_provincia, nombre_pais, diccionario_pais):
# 👉 L42: Define una función o método con parámetros opcionales.
        txt_editar_provincia = st.text_input("Modificar la provincia/estado/departamento:", value = nombre_provincia)
# 👉 L43: Definición de columna con su tipo de dato.
        tupla_editar_pais = tuple(diccionario_pais.keys())
# 👉 L44: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
        indice_pais = tupla_editar_pais.index(nombre_pais)
# 👉 L45: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
        editar_pais = st.selectbox("Ingresar Pais: ", tupla_editar_pais, index = indice_pais)
# 👉 L46: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
        id_pais_seleccionado = diccionario_pais[editar_pais]
# 👉 L47: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
        if st.button('Guardar Provincia'):
# 👉 L48: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
            if txt_editar_provincia:
# 👉 L49: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                #def actualizar_provincia(self, nom_provincia, id_provincia, id_pais):
# 👉 L50: Comentario existente en el código, usado para aclaraciones.
                self.db_provincia.actualizar_provincia(txt_editar_provincia, id_provincia, id_pais_seleccionado)
# 👉 L51: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                st.success('Provincia/Estado/Departamento Modificado con Éxito')
# 👉 L52: Llama a un componente de interfaz de Streamlit (entrada, tabla, botones, mensajes, etc.).
                time.sleep(1.5)
# 👉 L53: Pausa la ejecución durante los segundos indicados (espera).
                st.rerun()
# 👉 L54: Llama a un componente de interfaz de Streamlit (entrada, tabla, botones, mensajes, etc.).
            else:
# 👉 L55: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                st.error('ERROR: Falta ingresar una provincia/estado/departamento')
# 👉 L56: Llama a un componente de interfaz de Streamlit (entrada, tabla, botones, mensajes, etc.).

# 👉 L57: Línea en blanco para legibilidad.

# 👉 L58: Línea en blanco para legibilidad.
    def visualizar_provincias(self):
# 👉 L59: Define una función o método con parámetros opcionales.
        #df_provincias es un DataFrame de Pandas
# 👉 L60: Comentario existente en el código, usado para aclaraciones.
        df_provincias = self.db_provincia.obtener_provincias()
# 👉 L61: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
        
# 👉 L62: Línea en blanco para legibilidad.
        #st.dataframe es de Streamlit
# 👉 L63: Comentario existente en el código, usado para aclaraciones.
        diccionario_provincia_seleccionada = st.dataframe(df_provincias,
# 👉 L64: Separador de ítems (la línea termina en coma para continuar la definición).
                                                    #hide_index = True,
# 👉 L65: Comentario existente en el código, usado para aclaraciones.
                                                    selection_mode='single-row',
# 👉 L66: Separador de ítems (la línea termina en coma para continuar la definición).
                                                    on_select= 'rerun')
# 👉 L67: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
        
# 👉 L68: Línea en blanco para legibilidad.
        if diccionario_provincia_seleccionada['selection']['rows']:
# 👉 L69: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
            indice_provincia_seleccionada = diccionario_provincia_seleccionada['selection']['rows'][0]
# 👉 L70: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
            serie_provincia = df_provincias.loc[indice_provincia_seleccionada]
# 👉 L71: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
        
# 👉 L72: Línea en blanco para legibilidad.
            if st.button('Editar Provincia'):
# 👉 L73: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                df_pais = self.db_pais.obtener_paises()
# 👉 L74: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                diccionario_paises = dict(zip(df_pais['Nombre'],df_pais['ID País']))
# 👉 L75: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                id_provincia_seleccionada = int(serie_provincia['ID Provincia'])
# 👉 L76: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                self.editar_provincia(diccionario_pais = diccionario_paises,id_provincia = id_provincia_seleccionada,nombre_pais = str(serie_provincia.loc['País']), nombre_provincia = str(serie_provincia.loc['Provincia']))
# 👉 L77: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).

# 👉 L78: Línea en blanco para legibilidad.
        else:
# 👉 L79: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
            indice_provincia_seleccionada = None
# 👉 L80: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).

# 👉 L81: Línea en blanco para legibilidad.

# 👉 L82: Línea en blanco para legibilidad.
    def ingresar_provincias(self):
# 👉 L83: Define una función o método con parámetros opcionales.
        with st.form("formulario_provincia", clear_on_submit= True):
# 👉 L84: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
            txt_provincia = st.text_input('Ingrese la Provincia/Estado/Departamento', max_chars=50)
# 👉 L85: Definición de columna con su tipo de dato.
            df_pais = self.db_pais.obtener_paises()
# 👉 L86: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).

# 👉 L87: Línea en blanco para legibilidad.
            diccionario_paises = dict(zip(df_pais['Nombre'],df_pais['ID País']))
# 👉 L88: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
            tupla_paises = tuple(diccionario_paises.keys())
# 👉 L89: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
            
# 👉 L90: Línea en blanco para legibilidad.
            selector_pais = st.selectbox('Seleccionar un país: ',tupla_paises)
# 👉 L91: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
            id_pais = diccionario_paises[selector_pais]
# 👉 L92: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
            #if st.button('Agregar'):
# 👉 L93: Comentario existente en el código, usado para aclaraciones.
            if st.form_submit_button("Agregar Provincia"):
# 👉 L94: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                if txt_provincia:
# 👉 L95: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                    self.db_provincia.insertar_provincia(txt_provincia,id_pais)
# 👉 L96: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                    st.success('Provincia Agregada')
# 👉 L97: Llama a un componente de interfaz de Streamlit (entrada, tabla, botones, mensajes, etc.).
                    time.sleep(1.5)
# 👉 L98: Pausa la ejecución durante los segundos indicados (espera).
                    st.rerun()
# 👉 L99: Llama a un componente de interfaz de Streamlit (entrada, tabla, botones, mensajes, etc.).
                else:
# 👉 L100: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
                    st.error('Falta ingresar el nombre de la provincia/estado/departamento')
# 👉 L101: Llama a un componente de interfaz de Streamlit (entrada, tabla, botones, mensajes, etc.).
                    time.sleep(2)
# 👉 L102: Pausa la ejecución durante los segundos indicados (espera).

# 👉 L103: Línea en blanco para legibilidad.

# 👉 L104: Línea en blanco para legibilidad.
objeto_provincia = ComponentesProvincia()
# 👉 L105: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
objeto_provincia.visualizar_provincias()
# 👉 L106: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
objeto_provincia.ingresar_provincias()
# 👉 L107: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
```

## crear_base_de_datos_comentado.py
```
import duckdb
# 👉 L1: Importa la biblioteca estándar o de terceros para usar sus funciones.

# 👉 L2: Línea en blanco para legibilidad.
# Conectamos al nuevo archivo de base de datos DuckDB.
# 👉 L3: Comentario existente en el código, usado para aclaraciones.
# Si el archivo no existe, DuckDB lo creará automáticamente.
# 👉 L4: Comentario existente en el código, usado para aclaraciones.
# Si ya habían creado uno, eliminenlo antes de ejecutar este script.
# 👉 L5: Comentario existente en el código, usado para aclaraciones.
# Porque hay tablas que ya existen y no se pueden crear de nuevo.
# 👉 L6: Comentario existente en el código, usado para aclaraciones.
con = duckdb.connect("db_educacion.duckdb")
# 👉 L7: Abre/crea una conexión a la base de datos DuckDB (archivo local).

# 👉 L8: Línea en blanco para legibilidad.
# Fíjense que separé las secuencias de las tablas, para que sea más fácil de leer y mantener.
# 👉 L9: Comentario existente en el código, usado para aclaraciones.
# Antes las habíamos mezclado con cada tabla, pero ahora las agrupamos al inicio.
# 👉 L10: Comentario existente en el código, usado para aclaraciones.
sql_script = """
# 👉 L11: Comienza un bloque de SQL multilínea que define secuencias y/o tablas.
-- Secuencias
# 👉 L12: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
CREATE SEQUENCE IF NOT EXISTS sec_pais START 1;
# 👉 L13: DDL SQL: define una secuencia para autonumerar valores (IDs).
CREATE SEQUENCE IF NOT EXISTS sec_provincia START 1;
# 👉 L14: DDL SQL: define una secuencia para autonumerar valores (IDs).
CREATE SEQUENCE IF NOT EXISTS sec_ciudad START 1;
# 👉 L15: DDL SQL: define una secuencia para autonumerar valores (IDs).
CREATE SEQUENCE IF NOT EXISTS sec_calle START 1;
# 👉 L16: DDL SQL: define una secuencia para autonumerar valores (IDs).
CREATE SEQUENCE IF NOT EXISTS sec_direccion START 1;
# 👉 L17: DDL SQL: define una secuencia para autonumerar valores (IDs).
CREATE SEQUENCE IF NOT EXISTS sec_rol START 1;
# 👉 L18: DDL SQL: define una secuencia para autonumerar valores (IDs).
CREATE SEQUENCE IF NOT EXISTS sec_titulo_superior START 1;
# 👉 L19: DDL SQL: define una secuencia para autonumerar valores (IDs).
CREATE SEQUENCE IF NOT EXISTS sec_disciplina START 1;
# 👉 L20: DDL SQL: define una secuencia para autonumerar valores (IDs).
CREATE SEQUENCE IF NOT EXISTS sec_carrera START 1;
# 👉 L21: DDL SQL: define una secuencia para autonumerar valores (IDs).
CREATE SEQUENCE IF NOT EXISTS sec_catedra START 1;
# 👉 L22: DDL SQL: define una secuencia para autonumerar valores (IDs).
CREATE SEQUENCE IF NOT EXISTS sec_titulo_secundario START 1;
# 👉 L23: DDL SQL: define una secuencia para autonumerar valores (IDs).
CREATE SEQUENCE IF NOT EXISTS sec_categoria_nota START 1;
# 👉 L24: DDL SQL: define una secuencia para autonumerar valores (IDs).
CREATE SEQUENCE IF NOT EXISTS sec_calificacion START 1;
# 👉 L25: DDL SQL: define una secuencia para autonumerar valores (IDs).

# 👉 L26: Línea en blanco para legibilidad.
-- Tablas
# 👉 L27: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
CREATE TABLE IF NOT EXISTS pais (
# 👉 L28: DDL SQL: crea una tabla con sus columnas y restricciones.
    id_pais INTEGER DEFAULT nextval('sec_pais') PRIMARY KEY,
# 👉 L29: Columna con valor por defecto tomado desde una secuencia (autonumérico).
    nombre_pais VARCHAR(50) NOT NULL
# 👉 L30: Definición de columna con su tipo de dato.
);
# 👉 L31: Cierre de paréntesis del bloque (fin de definición).

# 👉 L32: Línea en blanco para legibilidad.
CREATE TABLE IF NOT EXISTS provincia_estado (
# 👉 L33: DDL SQL: crea una tabla con sus columnas y restricciones.
    id_provincia INTEGER DEFAULT nextval('sec_provincia')  PRIMARY KEY,
# 👉 L34: Columna con valor por defecto tomado desde una secuencia (autonumérico).
    nombre_provincia VARCHAR(50) NOT NULL,
# 👉 L35: Definición de columna con su tipo de dato.
    fk_pais INTEGER NOT NULL,
# 👉 L36: Definición de columna con su tipo de dato.
    FOREIGN KEY (fk_pais) REFERENCES pais(id_pais)
# 👉 L37: DDL SQL: define una clave foránea y su referencia a otra tabla.
);
# 👉 L38: Cierre de paréntesis del bloque (fin de definición).

# 👉 L39: Línea en blanco para legibilidad.
CREATE TABLE IF NOT EXISTS ciudad_municipio (
# 👉 L40: DDL SQL: crea una tabla con sus columnas y restricciones.
    id_ciudad INTEGER DEFAULT nextval('sec_ciudad') PRIMARY KEY,
# 👉 L41: Columna con valor por defecto tomado desde una secuencia (autonumérico).
    nombre_ciudad VARCHAR(55) NOT NULL,
# 👉 L42: Definición de columna con su tipo de dato.
    fk_provincia INTEGER NOT NULL,
# 👉 L43: Definición de columna con su tipo de dato.
    FOREIGN KEY (fk_provincia) REFERENCES provincia_estado(id_provincia)
# 👉 L44: DDL SQL: define una clave foránea y su referencia a otra tabla.
);
# 👉 L45: Cierre de paréntesis del bloque (fin de definición).

# 👉 L46: Línea en blanco para legibilidad.
CREATE TABLE IF NOT EXISTS calle (
# 👉 L47: DDL SQL: crea una tabla con sus columnas y restricciones.
    id_calle BIGINT DEFAULT nextval('sec_calle') PRIMARY KEY,
# 👉 L48: Columna con valor por defecto tomado desde una secuencia (autonumérico).
    nombre_calle VARCHAR(55) NOT NULL,
# 👉 L49: Definición de columna con su tipo de dato.
    fk_ciudad INTEGER NOT NULL,
# 👉 L50: Definición de columna con su tipo de dato.
    FOREIGN KEY (fk_ciudad) REFERENCES ciudad_municipio(id_ciudad)
# 👉 L51: DDL SQL: define una clave foránea y su referencia a otra tabla.
);
# 👉 L52: Cierre de paréntesis del bloque (fin de definición).

# 👉 L53: Línea en blanco para legibilidad.
CREATE TABLE IF NOT EXISTS direccion (
# 👉 L54: DDL SQL: crea una tabla con sus columnas y restricciones.
    id_direccion INTEGER DEFAULT nextval('sec_direccion') PRIMARY KEY,
# 👉 L55: Columna con valor por defecto tomado desde una secuencia (autonumérico).
    numero_direccion INTEGER NOT NULL,
# 👉 L56: Definición de columna con su tipo de dato.
    departamento VARCHAR(6),
# 👉 L57: Definición de columna con su tipo de dato.
    fk_calle BIGINT NOT NULL,
# 👉 L58: Definición de columna con su tipo de dato.
    FOREIGN KEY (fk_calle) REFERENCES calle(id_calle)
# 👉 L59: DDL SQL: define una clave foránea y su referencia a otra tabla.
);
# 👉 L60: Cierre de paréntesis del bloque (fin de definición).

# 👉 L61: Línea en blanco para legibilidad.
CREATE TABLE IF NOT EXISTS persona (
# 👉 L62: DDL SQL: crea una tabla con sus columnas y restricciones.
    matricula_persona VARCHAR(45) PRIMARY KEY,
# 👉 L63: Definición de columna con su tipo de dato.
    nombre_persona VARCHAR(45) NOT NULL,
# 👉 L64: Definición de columna con su tipo de dato.
    apellido_persona VARCHAR(45) NOT NULL,
# 👉 L65: Definición de columna con su tipo de dato.
    dni_persona INTEGER NOT NULL,
# 👉 L66: Definición de columna con su tipo de dato.
    fecha_nac_persona DATE NOT NULL,
# 👉 L67: Definición de columna con su tipo de dato.
    genero_persona VARCHAR(1) NOT NULL CHECK genero_persona IN ('M','F','O')),
# 👉 L68: Definición de columna con su tipo de dato.
    email_persona VARCHAR(60),
# 👉 L69: Definición de columna con su tipo de dato.
    contraseña_persona VARCHAR(70),
# 👉 L70: Definición de columna con su tipo de dato.
    fk_direccion INTEGER NOT NULL,
# 👉 L71: Definición de columna con su tipo de dato.
    FOREIGN KEY (fk_direccion) REFERENCES direccion(id_direccion)
# 👉 L72: DDL SQL: define una clave foránea y su referencia a otra tabla.
);
# 👉 L73: Cierre de paréntesis del bloque (fin de definición).

# 👉 L74: Línea en blanco para legibilidad.
CREATE TABLE IF NOT EXISTS rol (
# 👉 L75: DDL SQL: crea una tabla con sus columnas y restricciones.
    id_rol INTEGER DEFAULT nextval('sec_rol') PRIMARY KEY,
# 👉 L76: Columna con valor por defecto tomado desde una secuencia (autonumérico).
    nombre_rol VARCHAR(45) NOT NULL
# 👉 L77: Definición de columna con su tipo de dato.
);
# 👉 L78: Cierre de paréntesis del bloque (fin de definición).

# 👉 L79: Línea en blanco para legibilidad.
CREATE TABLE IF NOT EXISTS persona_has_rol (
# 👉 L80: DDL SQL: crea una tabla con sus columnas y restricciones.
    fk_matricula_persona VARCHAR(45) NOT NULL,
# 👉 L81: Definición de columna con su tipo de dato.
    fk_rol INTEGER NOT NULL,
# 👉 L82: Definición de columna con su tipo de dato.
    PRIMARY KEY (fk_matricula_persona, fk_rol),
# 👉 L83: DDL SQL: define la clave primaria (identificador único).
    FOREIGN KEY (fk_matricula_persona) REFERENCES persona(matricula_persona),
# 👉 L84: DDL SQL: define una clave foránea y su referencia a otra tabla.
    FOREIGN KEY (fk_rol) REFERENCES rol(id_rol)
# 👉 L85: DDL SQL: define una clave foránea y su referencia a otra tabla.
);
# 👉 L86: Cierre de paréntesis del bloque (fin de definición).

# 👉 L87: Línea en blanco para legibilidad.
CREATE TABLE IF NOT EXISTS profesor (
# 👉 L88: DDL SQL: crea una tabla con sus columnas y restricciones.
    matricula_persona VARCHAR(45) PRIMARY KEY,
# 👉 L89: Definición de columna con su tipo de dato.
    fecha_ingreso_profesor DATE NOT NULL,
# 👉 L90: Definición de columna con su tipo de dato.
    FOREIGN KEY (matricula_persona) REFERENCES persona(matricula_persona)
# 👉 L91: DDL SQL: define una clave foránea y su referencia a otra tabla.
);
# 👉 L92: Cierre de paréntesis del bloque (fin de definición).

# 👉 L93: Línea en blanco para legibilidad.
CREATE TABLE IF NOT EXISTS titulo_superior (
# 👉 L94: DDL SQL: crea una tabla con sus columnas y restricciones.
    id_titulo INTEGER DEFAULT nextval('sec_titulo_superior') PRIMARY KEY,
# 👉 L95: Columna con valor por defecto tomado desde una secuencia (autonumérico).
    nombre_titulo VARCHAR(45) NOT NULL
# 👉 L96: Definición de columna con su tipo de dato.
);
# 👉 L97: Cierre de paréntesis del bloque (fin de definición).

# 👉 L98: Línea en blanco para legibilidad.
CREATE TABLE IF NOT EXISTS profesor_has_titulo (
# 👉 L99: DDL SQL: crea una tabla con sus columnas y restricciones.
    fk_matricula_profesor VARCHAR(45) NOT NULL,
# 👉 L100: Definición de columna con su tipo de dato.
    fk_titulo INTEGER NOT NULL,
# 👉 L101: Definición de columna con su tipo de dato.
    PRIMARY KEY (fk_matricula_profesor, fk_titulo),
# 👉 L102: DDL SQL: define la clave primaria (identificador único).
    FOREIGN KEY (fk_matricula_profesor) REFERENCES profesor(matricula_persona),
# 👉 L103: DDL SQL: define una clave foránea y su referencia a otra tabla.
    FOREIGN KEY (fk_titulo) REFERENCES titulo_superior(id_titulo)
# 👉 L104: DDL SQL: define una clave foránea y su referencia a otra tabla.
);
# 👉 L105: Cierre de paréntesis del bloque (fin de definición).

# 👉 L106: Línea en blanco para legibilidad.
CREATE TABLE IF NOT EXISTS disciplina (
# 👉 L107: DDL SQL: crea una tabla con sus columnas y restricciones.
    id_disciplina INTEGER DEFAULT nextval('sec_disciplina') PRIMARY KEY,
# 👉 L108: Columna con valor por defecto tomado desde una secuencia (autonumérico).
    nombre_disciplina VARCHAR(45) NOT NULL
# 👉 L109: Definición de columna con su tipo de dato.
);
# 👉 L110: Cierre de paréntesis del bloque (fin de definición).

# 👉 L111: Línea en blanco para legibilidad.
CREATE TABLE IF NOT EXISTS carrera (
# 👉 L112: DDL SQL: crea una tabla con sus columnas y restricciones.
    id_carrera INTEGER DEFAULT nextval('sec_carrera') PRIMARY KEY,
# 👉 L113: Columna con valor por defecto tomado desde una secuencia (autonumérico).
    nombre_carrera VARCHAR(45) NOT NULL,
# 👉 L114: Definición de columna con su tipo de dato.
    fk_disciplina INTEGER NOT NULL,
# 👉 L115: Definición de columna con su tipo de dato.
    FOREIGN KEY (fk_disciplina) REFERENCES disciplina(id_disciplina)
# 👉 L116: DDL SQL: define una clave foránea y su referencia a otra tabla.
);
# 👉 L117: Cierre de paréntesis del bloque (fin de definición).

# 👉 L118: Línea en blanco para legibilidad.
CREATE TABLE IF NOT EXISTS catedra (
# 👉 L119: DDL SQL: crea una tabla con sus columnas y restricciones.
    id_catedra INTEGER DEFAULT nextval('sec_catedra') PRIMARY KEY,
# 👉 L120: Columna con valor por defecto tomado desde una secuencia (autonumérico).
    nombre_catedra VARCHAR(45) NOT NULL,
# 👉 L121: Definición de columna con su tipo de dato.
    fk_carrera INTEGER NOT NULL,
# 👉 L122: Definición de columna con su tipo de dato.
    FOREIGN KEY (fk_carrera) REFERENCES carrera(id_carrera)
# 👉 L123: DDL SQL: define una clave foránea y su referencia a otra tabla.
);
# 👉 L124: Cierre de paréntesis del bloque (fin de definición).

# 👉 L125: Línea en blanco para legibilidad.
CREATE TABLE IF NOT EXISTS profesor_has_catedra (
# 👉 L126: DDL SQL: crea una tabla con sus columnas y restricciones.
    fk_profesor VARCHAR(45) NOT NULL,
# 👉 L127: Definición de columna con su tipo de dato.
    fk_catedra INTEGER NOT NULL,
# 👉 L128: Definición de columna con su tipo de dato.
    PRIMARY KEY (fk_profesor, fk_catedra),
# 👉 L129: DDL SQL: define la clave primaria (identificador único).
    FOREIGN KEY (fk_profesor) REFERENCES profesor(matricula_persona),
# 👉 L130: DDL SQL: define una clave foránea y su referencia a otra tabla.
    FOREIGN KEY (fk_catedra) REFERENCES catedra(id_catedra)
# 👉 L131: DDL SQL: define una clave foránea y su referencia a otra tabla.
);
# 👉 L132: Cierre de paréntesis del bloque (fin de definición).

# 👉 L133: Línea en blanco para legibilidad.
CREATE TABLE IF NOT EXISTS titulo_secundario (
# 👉 L134: DDL SQL: crea una tabla con sus columnas y restricciones.
    id_titulo_secundario INTEGER DEFAULT nextval('sec_titulo_secundario') PRIMARY KEY,
# 👉 L135: Columna con valor por defecto tomado desde una secuencia (autonumérico).
    nombre_titulo_secundario VARCHAR(65) NOT NULL
# 👉 L136: Definición de columna con su tipo de dato.
);
# 👉 L137: Cierre de paréntesis del bloque (fin de definición).

# 👉 L138: Línea en blanco para legibilidad.
CREATE TABLE IF NOT EXISTS alumno (
# 👉 L139: DDL SQL: crea una tabla con sus columnas y restricciones.
    matricula_alumno VARCHAR(45) PRIMARY KEY,
# 👉 L140: Definición de columna con su tipo de dato.
    fk_titulo_secundario INTEGER NOT NULL,
# 👉 L141: Definición de columna con su tipo de dato.
    FOREIGN KEY (matricula_alumno) REFERENCES persona(matricula_persona),
# 👉 L142: DDL SQL: define una clave foránea y su referencia a otra tabla.
    FOREIGN KEY (fk_titulo_secundario) REFERENCES titulo_secundario(id_titulo_secundario)
# 👉 L143: DDL SQL: define una clave foránea y su referencia a otra tabla.
);
# 👉 L144: Cierre de paréntesis del bloque (fin de definición).

# 👉 L145: Línea en blanco para legibilidad.
CREATE TABLE IF NOT EXISTS alumno_has_catedra (
# 👉 L146: DDL SQL: crea una tabla con sus columnas y restricciones.
    fk_catedra INTEGER NOT NULL,
# 👉 L147: Definición de columna con su tipo de dato.
    fk_alumno VARCHAR(45) NOT NULL,
# 👉 L148: Definición de columna con su tipo de dato.
    PRIMARY KEY (fk_catedra, fk_alumno),
# 👉 L149: DDL SQL: define la clave primaria (identificador único).
    FOREIGN KEY (fk_catedra) REFERENCES catedra(id_catedra),
# 👉 L150: DDL SQL: define una clave foránea y su referencia a otra tabla.
    FOREIGN KEY (fk_alumno) REFERENCES alumno(matricula_alumno)
# 👉 L151: DDL SQL: define una clave foránea y su referencia a otra tabla.
);
# 👉 L152: Cierre de paréntesis del bloque (fin de definición).

# 👉 L153: Línea en blanco para legibilidad.
CREATE TABLE IF NOT EXISTS categoria_calificacion (
# 👉 L154: DDL SQL: crea una tabla con sus columnas y restricciones.
    id_categoria INTEGER DEFAULT nextval('sec_categoria_nota') PRIMARY KEY,
# 👉 L155: Columna con valor por defecto tomado desde una secuencia (autonumérico).
    nombre_categoria VARCHAR(60)
# 👉 L156: Definición de columna con su tipo de dato.
);
# 👉 L157: Cierre de paréntesis del bloque (fin de definición).

# 👉 L158: Línea en blanco para legibilidad.
CREATE TABLE IF NOT EXISTS directivo (
# 👉 L159: DDL SQL: crea una tabla con sus columnas y restricciones.
    matricula_directivo VARCHAR(45) PRIMARY KEY,
# 👉 L160: Definición de columna con su tipo de dato.
    FOREIGN KEY (matricula_directivo) REFERENCES persona(matricula_persona)
# 👉 L161: DDL SQL: define una clave foránea y su referencia a otra tabla.
);
# 👉 L162: Cierre de paréntesis del bloque (fin de definición).

# 👉 L163: Línea en blanco para legibilidad.
CREATE TABLE IF NOT EXISTS directivo_has_titulo (
# 👉 L164: DDL SQL: crea una tabla con sus columnas y restricciones.
    fk_matricula_directivo VARCHAR(45) NOT NULL,
# 👉 L165: Definición de columna con su tipo de dato.
    fk_titulo INTEGER NOT NULL,
# 👉 L166: Definición de columna con su tipo de dato.
    PRIMARY KEY (fk_matricula_directivo, fk_titulo),
# 👉 L167: DDL SQL: define la clave primaria (identificador único).
    FOREIGN KEY (fk_matricula_directivo) REFERENCES directivo(matricula_directivo),
# 👉 L168: DDL SQL: define una clave foránea y su referencia a otra tabla.
    FOREIGN KEY (fk_titulo) REFERENCES titulo_superior(id_titulo)
# 👉 L169: DDL SQL: define una clave foránea y su referencia a otra tabla.
);
# 👉 L170: Cierre de paréntesis del bloque (fin de definición).

# 👉 L171: Línea en blanco para legibilidad.
CREATE TABLE IF NOT EXISTS calificacion (
# 👉 L172: DDL SQL: crea una tabla con sus columnas y restricciones.
    id_calificacion INTEGER DEFAULT nextval('sec_calificacion') PRIMARY KEY,
# 👉 L173: Columna con valor por defecto tomado desde una secuencia (autonumérico).
    fk_profesor VARCHAR(45) NOT NULL,
# 👉 L174: Definición de columna con su tipo de dato.
    fk_catedra INTEGER NOT NULL,
# 👉 L175: Definición de columna con su tipo de dato.
    fk_directivo VARCHAR(45) NOT NULL,
# 👉 L176: Definición de columna con su tipo de dato.
    fk_alumno VARCHAR(45) NOT NULL,
# 👉 L177: Definición de columna con su tipo de dato.
    fk_categoria INTEGER NOT NULL,
# 👉 L178: Definición de columna con su tipo de dato.
    nota_calificacion DOUBLE,
# 👉 L179: Definición de columna con su tipo de dato.
    descripcion_calificacion TEXT,
# 👉 L180: Definición de columna con su tipo de dato.
    FOREIGN KEY (fk_profesor) REFERENCES profesor(matricula_persona),
# 👉 L181: DDL SQL: define una clave foránea y su referencia a otra tabla.
    FOREIGN KEY (fk_catedra) REFERENCES catedra(id_catedra),
# 👉 L182: DDL SQL: define una clave foránea y su referencia a otra tabla.
    FOREIGN KEY (fk_directivo) REFERENCES directivo(matricula_directivo),
# 👉 L183: DDL SQL: define una clave foránea y su referencia a otra tabla.
    FOREIGN KEY (fk_alumno) REFERENCES alumno(matricula_alumno),
# 👉 L184: DDL SQL: define una clave foránea y su referencia a otra tabla.
    FOREIGN KEY (fk_categoria) REFERENCES categoria_calificacion(id_categoria)
# 👉 L185: DDL SQL: define una clave foránea y su referencia a otra tabla.
);
# 👉 L186: Cierre de paréntesis del bloque (fin de definición).
"""
# 👉 L187: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).

# 👉 L188: Línea en blanco para legibilidad.
# Ejecutar el script
# 👉 L189: Comentario existente en el código, usado para aclaraciones.
con.execute(sql_script)
# 👉 L190: Ejecuta una sentencia SQL en la conexión abierta.
con.close()
# 👉 L191: Cierra la conexión a la base de datos.
```

## diccionario_básico_comentado.py
```
diccionario_defecto = {
# 👉 L1: Inicia un diccionario (clave: valor).
    'Argentina':1,
# 👉 L2: Separador de ítems (la línea termina en coma para continuar la definición).
    'Brasil':2,
# 👉 L3: Separador de ítems (la línea termina en coma para continuar la definición).
    'Chile':3
# 👉 L4: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
}
# 👉 L5: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).

# 👉 L6: Línea en blanco para legibilidad.
pais_buscado = input('Ingrese el país: ')
# 👉 L7: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).

# 👉 L8: Línea en blanco para legibilidad.
print(diccionario_defecto[pais_buscado])
# 👉 L9: Muestra información por consola (salida estándar).
```

## ejemplo_df_serie_comentado.py
```
import pandas as pd
# 👉 L1: Importa la biblioteca estándar o de terceros para usar sus funciones.
import random as rd
# 👉 L2: Importa la biblioteca estándar o de terceros para usar sus funciones.

# 👉 L3: Línea en blanco para legibilidad.
lista_nota_1 = []
# 👉 L4: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
lista_nota_2 = []
# 👉 L5: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
for i in range(4):
# 👉 L6: Bucle for que se repite una cantidad de veces dada por range.
    lista_nota_1.append(rd.randint(1,10))
# 👉 L7: Agrega un elemento al final de una lista.
    lista_nota_2.append(rd.randint(1,10))
# 👉 L8: Agrega un elemento al final de una lista.

# 👉 L9: Línea en blanco para legibilidad.
diccionario = {
# 👉 L10: Inicia un diccionario (clave: valor).
    'Nombres' : ['A','B','C','D'],
# 👉 L11: Separador de ítems (la línea termina en coma para continuar la definición).
    'Nota_Matemáticas' : lista_nota_1,
# 👉 L12: Separador de ítems (la línea termina en coma para continuar la definición).
    'Nota_literatura': lista_nota_2
# 👉 L13: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
}
# 👉 L14: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).

# 👉 L15: Línea en blanco para legibilidad.
df_notas = pd.DataFrame(diccionario)
# 👉 L16: Crea un DataFrame de pandas a partir de un diccionario u otra estructura.

# 👉 L17: Línea en blanco para legibilidad.
print(df_notas)
# 👉 L18: Muestra información por consola (salida estándar).

# 👉 L19: Línea en blanco para legibilidad.
indice_buscado = int(input('Ingresar el índice del alumno: '))
# 👉 L20: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).

# 👉 L21: Línea en blanco para legibilidad.
print(df_notas.loc[indice_buscado])
# 👉 L22: Muestra información por consola (salida estándar).
```

## requirements_comentado.md
```
streamlit
# 👉 L1: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
pyarrow
# 👉 L2: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
reportlab
# 👉 L3: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
python-dotenv
# 👉 L4: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
pillow
# 👉 L5: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
```

## uso_zip_comentado.py
```
lista_1 = [2,4,32,634]
# 👉 L1: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).
lista_2 = [5,9,64,21]
# 👉 L2: Instrucción de propósito específico dentro del flujo (no coincide con reglas comunes).

# 👉 L3: Línea en blanco para legibilidad.
for i, j in zip(lista_1, lista_2):
# 👉 L4: Itera en paralelo sobre múltiples listas con zip.
    print(i,j)
# 👉 L5: Muestra información por consola (salida estándar).
```
