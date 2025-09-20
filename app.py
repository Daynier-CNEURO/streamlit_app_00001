import streamlit as st
import pandas as pd 

st.write('Mostrando texto y un data Frame simple de Pandas')
df = pd.DataFrame(
    {'first_column': [1,2,3,4],
     'second_column': [5,6,7,8]}
)

#DOS FORMAS DE IMPRIMIR EN STREAMLIT CON O SIN ST.WRITE
st.write(df)
df

#lista de mascotas mostrada en un selector multiple
pets = ['dog','cat','bird']
pet = st.radio("Pick a pet", pets)
st.write(pet)#mostrando la mascota seleccionada

# muestra un slider para seleccionar un numero entre 0 y 100 
# luego imprime el numero 
number = st.slider('Slider to select a number between 0 and 100 ')
st.write(number)

# grafico de barras simple
st.bar_chart(df, x = 'first_column',y ='second_column') 