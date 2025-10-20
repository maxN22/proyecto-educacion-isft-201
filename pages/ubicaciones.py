import streamlit as st

from ubicaciones.archivo_pais import main_paises
from ubicaciones.archivo_provincia import main_provincia
from ubicaciones.archivo_ciudad import main_ciudad
from ubicaciones.archivo_calle import main
from ubicaciones.archivo_direccion import Direccion

tab_pais, tab_provincia, tab_ciudad = st.tabs(['País','Provincia', 'Ciudad'])

with tab_pais:
    main_paises()
with tab_provincia:
    main_provincia()
with tab_ciudad:
    main_ciudad()