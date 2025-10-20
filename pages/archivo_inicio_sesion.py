import streamlit as st
import pandas as pd

from pages.archivo_directivo import Directivo
from pages.archivo_persona import Persona
from pages.archivo_profesor import Profesor
from pages.archivo_alumno import Alumno


objeto_directivo = Directivo()
objeto_directivo.obtener_directivo()