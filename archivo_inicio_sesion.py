import streamlit as st
import pandas as pd

from archivo_directivo import Directivo
from archivo_persona import Persona
from archivo_profesor import Profesor
from archivo_alumno import Alumno


objeto_directivo = Directivo()
objeto_directivo.obtener_directivo()