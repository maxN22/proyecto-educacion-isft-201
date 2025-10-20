import streamlit as st
"""
    ## Estadísticas de vendedores
    Crear un algoritmo para calcular la comisión que va a tener cada vendedor de una concesionaria, dependiendo de la cantidad de autos
    que haya vendido. Todos tienen un sueldo base de U$ 1500
    - Si vendieron más de 25 unidades, se va a calcular un 5% de comisión.
    - Si vendieron más de 45 unidades, se va a calcular un 7% de comisión.
    - Si vendieron más de 75 unidades, se va a calcular un 10% de comisión.
    ---
    > Son 3 vendedores
    > El usuario debe ingresar manualmente los siguientes datos:
        - Nombre de los vendedores
        - Cantidad de unidades vendidas
        - Dinero Generado
"""

if 'datos_vendedores' not in st.session_state:
    st.session_state['datos_vendedores'] = {}


nombre_vendedor = st.text_input("Ingrese el nombre del vendedor: ")
cantidad_autos = st.number_input("Ingrese la cantidad de autos vendidos: ", step=1)
dinero_generado = st.number_input("Ingrese la cantidad de dinero generado: ")

comision = 0
if 25 < cantidad_autos <= 45:
    comision = dinero_generado * 0.05

if 45 < cantidad_autos <= 75:
    comision = dinero_generado * 0.07

if cantidad_autos > 75:
    comision = dinero_generado * 0.10

btn_guardar_datos = st.button('Guardar Datos')


if btn_guardar_datos:
    st.session_state['datos_vendedores'].update({nombre_vendedor: [cantidad_autos, dinero_generado, comision]})
    st.write(st.session_state)

