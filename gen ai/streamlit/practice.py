import streamlit as st
st.title("welcome")
st.subheader("to the selector ")
st.text("choose your language")
st.write("anyone")


lan=st.selectbox("language",["c","c++","python","js"])
st.write(f"you choose \t{lan}")
st.success(f"{lan} is a great option")