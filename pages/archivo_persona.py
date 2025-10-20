import pandas as pd
import streamlit as st

class Persona:
    def __init__(self, matricula=None, nombre=None, apellido=None):
        self.matricula = matricula
        self.nombre = nombre
        self.apellido = apellido
