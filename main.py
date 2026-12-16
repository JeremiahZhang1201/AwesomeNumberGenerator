import numpy as np
import streamlit as st
import random

list = np.zeros(20)

#print(list)

st.title("Hello Ram 👋")
st.title("The Awesome Number Generator")
st.markdown(
    """ 
    :rainbow[This is where we can sing a little bit with a random number.]

    """
)

if st.button("Random Number!"):
    st.balloons()
    st.header(random.randint(1,10))


