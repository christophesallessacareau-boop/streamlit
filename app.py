import streamlit as st
import pandas as pd
import numpy as np

st.title("My Streamlit App")

if st.button("Click me"):
    st.write("Button clicked!")
else:
    st.write("Button not clicked yet.")

with st.sidebar:
    st.header("About App")
    st.write("This is an app")
st.header("This is a header with a divider", divider="rainbow")
st.markdown('this is created using st.markdown')
st.markdown('''
    :red[Streamlit] :orange[in] :green[beautiful] :rainbow[colours]''')
st.markdown('''
    :tulip: :rose: :sunflower:''')
st.subheader("Value Selection")
col1,col2=st.columns (2)

with col1:
    x=st.slider('Select a value',1, 10)
with col2:
    st.write(f"The value of :blue[**x**] is **{x}**")

st.subheader("Area Chart")
chart_data = pd.DataFrame(np.random.randn(20, 3), columns=['a', 'b', 'c'])
st.area_chart(chart_data)
