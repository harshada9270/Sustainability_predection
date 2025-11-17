import streamlit as st
import pickle
import numpy as np

#LOAD THE MODEL
with open('lrmodel_sustainable.pkl', 'rb') as file:
    model = pickle.load(file)

#title for application
st.title('Sustainability checker for Green Technology Companies')

#user input
carbon_emission = st.number_input('Enter Carbon Emission',min_value=0.0,format="%f")
energy_output = st.number_input('Enter Energy output',min_value=0.0,format="%f")
renewability_index = st.number_input('Enter Renewability index',min_value=0.0,format="%f")
cost_efficiency = st.number_input('Enter Cost efficiency',min_value=0.0,format="%f")

#code for prediction
if st.button('Predict'):
    input_data = np.array([[carbon_emission, energy_output, renewability_index, cost_efficiency]])
    prediction = model.predict(input_data)
    #display the result
    if prediction[0] == 1:
        st.write("It is Sustainable")
    else:
        st.write("It is Not Sustainable")
