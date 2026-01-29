import streamlit as st
import numpy as np
import pickle


with open('model.pkl', 'rb') as f:
    model = pickle.load(f)


st.title('Iris species prediction app')
sepal_length = st.number_input('Sepal Length ',0.0,10.0,5.0)
sepal_width = st.number_input('Sepal Width ',0.0,10.0,5.0)
petal_length = st.number_input('Petal Length ',0.0,10.0,5.0)
petal_width = st.number_input('Petal Width ',0.0,10.0,5.0)
predict =st.button('Predict feature')

#predicting the form submition button
if predict:
    input_data=np.array([[sepal_length,sepal_width,petal_length,petal_width]])
  
prediction = model.predict(input_data)

# Model may return numeric index or string
if isinstance(prediction[0], str):
    # Model returns species name directly
    predicted_species = prediction[0].title()
else:
    # Model returns numeric index
    species = ['setosa', 'versicolor', 'virginica']
    predicted_species = species[int(prediction[0])]

# Display result
st.success(f"Predicted species is {predicted_species}")


