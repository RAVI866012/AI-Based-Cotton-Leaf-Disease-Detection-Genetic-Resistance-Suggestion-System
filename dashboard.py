import streamlit as st

st.title("📊 Dashboard")

st.write("Welcome to your dashboard")

col1,col2,col3 = st.columns(3)

col1.metric("Total Uploads",10)
col2.metric("Diseases Detected",7)
col3.metric("Accuracy", "87%")

st.page_link("pages/upload_leaf.py",label="Upload Leaf Image")
st.page_link("pages/my_predictions.py",label="My Predictions")
st.page_link("pages/profile.py",label="Profile")