import streamlit as st

st.title("Streamlit Application")
st.header("streamlit header")
st.subheader("welcome to streamlit")
st.text("This is a simple Streamlit app.")
st.write("Hello, Streamlit!")
st.markdown("This is a markdown header")
st.caption("this is caption")

import streamlit as st

name = st.text_input("Adheera")
st.write("Your name is", name)


age = st.number_input("enter age", 18,70,23)

gender = st.radio("Gender",['male','female','other'])
dob = st.date_input("date of birth")
hobby = st.multiselect("hobbies",['reading','sports','music','travelling'])
submit = st.button("submit")

import pandas as pd
df =pd.DataFrame({
    'name':['adheera','suryavardhan','rocky'],
    'age':[23, 24, 22]})
st.dataframe(df)

df = pd.DataFrame({
    'name': ['adheera', 'suryavardhan', 'rocky'],
    'age': [20, 25, 30]
})

st.bar_chart(df, x='name', y='age')

line_chart_data = pd.DataFrame({
    'month': ['jan', 'feb', 'mar', 'apr'],
    'sales': [200, 300, 400, 500],
    'expenses': [100, 150, 200, 250]
})

st.line_chart(line_chart_data, x='month', y=['sales', 'expenses'])

import streamlit as st
import pandas as pd

scatter_chart_data = pd.DataFrame({
    'x': [10, 20, 30, 40, 50, 25, 23, 35],
    'y': [100, 150, 200, 250, 300, 350, 180, 220],
    'category': ['A', 'B', 'A', 'B', 'A', 'B', 'A', 'B']
})

st.scatter_chart(scatter_chart_data, x='x', y='y')



import time

st.write("Waiting for 5 seconds...")
time.sleep(5)
st.success("Done!")





