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


### 4.2 Diagrama ER (aproximado)
> Generado automáticamente a partir del script SQL.

```mermaid
erDiagram
  pais {{
    INTEGER id_pais
    VARCHAR(50) nombre_pais
  }}
  provincia_estado {{
    INTEGER id_provincia
    VARCHAR(50) nombre_provincia
    INTEGER fk_pais
  }}
  ciudad_municipio {{
    INTEGER id_ciudad
    VARCHAR(55) nombre_ciudad
    INTEGER fk_provincia
  }}
  calle {{
    BIGINT id_calle
    VARCHAR(55) nombre_calle
    INTEGER fk_ciudad
  }}
  direccion {{
    INTEGER id_direccion
    INTEGER numero_direccion
    VARCHAR(6) departamento
    BIGINT fk_calle
  }}
  persona {{
    VARCHAR(45) matricula_persona
    VARCHAR(45) nombre_persona
    VARCHAR(45) apellido_persona
    INTEGER dni_persona
    DATE fecha_nac_persona
    VARCHAR(1) genero_persona
    VARCHAR(60) email_persona
    VARCHAR(70) contraseña_persona
    INTEGER fk_direccion
  }}
  rol {{
    INTEGER id_rol
    VARCHAR(45) nombre_rol
  }}
  persona_has_rol {{
    VARCHAR(45) fk_matricula_persona
    INTEGER fk_rol
  }}
  profesor {{
    VARCHAR(45) matricula_persona
    DATE fecha_ingreso_profesor
  }}
  titulo_superior {{
    INTEGER id_titulo
    VARCHAR(45) nombre_titulo
  }}
  profesor_has_titulo {{
    VARCHAR(45) fk_matricula_profesor
    INTEGER fk_titulo
  }}
  disciplina {{
    INTEGER id_disciplina
    VARCHAR(45) nombre_disciplina
  }}
  carrera {{
    INTEGER id_carrera
    VARCHAR(45) nombre_carrera
    INTEGER fk_disciplina
  }}
  catedra {{
    INTEGER id_catedra
    VARCHAR(45) nombre_catedra
    INTEGER fk_carrera
  }}
  profesor_has_catedra {{
    VARCHAR(45) fk_profesor
    INTEGER fk_catedra
  }}
  titulo_secundario {{
    INTEGER id_titulo_secundario
    VARCHAR(65) nombre_titulo_secundario
  }}
  alumno {{
    VARCHAR(45) matricula_alumno
    INTEGER fk_titulo_secundario
  }}
  alumno_has_catedra {{
    INTEGER fk_catedra
    VARCHAR(45) fk_alumno
  }}
  categoria_calificacion {{
    INTEGER id_categoria
    VARCHAR(60) nombre_categoria
  }}
  directivo {{
    VARCHAR(45) matricula_directivo
  }}
  directivo_has_titulo {{
    VARCHAR(45) fk_matricula_directivo
    INTEGER fk_titulo
  }}
  calificacion {{
    INTEGER id_calificacion
    VARCHAR(45) fk_profesor
    INTEGER fk_catedra
    VARCHAR(45) fk_directivo
    VARCHAR(45) fk_alumno
    INTEGER fk_categoria
    DOUBLE nota_calificacion
    TEXT descripcion_calificacion
  }}
  provincia_estado }}o--|| {{ pais : "fk_pais→id_pais"
  ciudad_municipio }}o--|| {{ provincia_estado : "fk_provincia→id_provincia"
  calle }}o--|| {{ ciudad_municipio : "fk_ciudad→id_ciudad"
  direccion }}o--|| {{ calle : "fk_calle→id_calle"
  persona }}o--|| {{ direccion : "fk_direccion→id_direccion"
  persona_has_rol }}o--|| {{ persona : "fk_matricula_persona→matricula_persona"
  persona_has_rol }}o--|| {{ rol : "fk_rol→id_rol"
  profesor }}o--|| {{ persona : "matricula_persona→matricula_persona"
  profesor_has_titulo }}o--|| {{ profesor : "fk_matricula_profesor→matricula_persona"
  profesor_has_titulo }}o--|| {{ titulo_superior : "fk_titulo→id_titulo"
  carrera }}o--|| {{ disciplina : "fk_disciplina→id_disciplina"
  catedra }}o--|| {{ carrera : "fk_carrera→id_carrera"
  profesor_has_catedra }}o--|| {{ profesor : "fk_profesor→matricula_persona"
  profesor_has_catedra }}o--|| {{ catedra : "fk_catedra→id_catedra"
  alumno }}o--|| {{ persona : "matricula_alumno→matricula_persona"
  alumno }}o--|| {{ titulo_secundario : "fk_titulo_secundario→id_titulo_secundario"
  alumno_has_catedra }}o--|| {{ catedra : "fk_catedra→id_catedra"
  alumno_has_catedra }}o--|| {{ alumno : "fk_alumno→matricula_alumno"
  directivo }}o--|| {{ persona : "matricula_directivo→matricula_persona"
  directivo_has_titulo }}o--|| {{ directivo : "fk_matricula_directivo→matricula_directivo"
  directivo_has_titulo }}o--|| {{ titulo_superior : "fk_titulo→id_titulo"
  calificacion }}o--|| {{ profesor : "fk_profesor→matricula_persona"
  calificacion }}o--|| {{ catedra : "fk_catedra→id_catedra"
  calificacion }}o--|| {{ directivo : "fk_directivo→matricula_directivo"
  calificacion }}o--|| {{ alumno : "fk_alumno→matricula_alumno"
  calificacion }}o--|| {{ categoria_calificacion : "fk_categoria→id_categoria"
```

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
