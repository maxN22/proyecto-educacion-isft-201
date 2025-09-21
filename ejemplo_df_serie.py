import pandas as pd
import random as rd

lista_nota_1 = []
lista_nota_2 = []
for i in range(4):
    lista_nota_1.append(rd.randint(1,10))
    lista_nota_2.append(rd.randint(1,10))

diccionario = {
    'Nombres' : ['A','B','C','D'],
    'Nota_Matemáticas' : lista_nota_1,
    'Nota_literatura': lista_nota_2
}

df_notas = pd.DataFrame(diccionario)

print(df_notas)

indice_buscado = int(input('Ingresar el índice del alumno: '))

print(df_notas.loc[indice_buscado])