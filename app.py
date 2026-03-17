import streamlit as st
import pandas as pd

st.set_page_config(page_title="Cotton AI System",layout="wide")

st.title("🌱 Cotton Disease AI System")

menu = ["Home","Login","Sign Up"]
choice = st.sidebar.selectbox("Menu",menu)

def load_users():
    try:
        return pd.read_csv("users.csv")
    except:
        return pd.DataFrame(columns=["username","password"])

def save_user(username,password):
    df = load_users()
    df.loc[len(df)] = [username,password]
    df.to_csv("users.csv",index=False)

if choice == "Home":
    st.write("Welcome to Cotton Disease & DNA Prediction System")

elif choice == "Sign Up":
    user = st.text_input("Username")
    pwd = st.text_input("Password",type="password")

    if st.button("Create Account"):
        save_user(user,pwd)
        st.success("Account Created")

elif choice == "Login":
    user = st.text_input("Username")
    pwd = st.text_input("Password",type="password")

    if st.button("Login"):
        df = load_users()
        if ((df["username"]==user) & (df["password"]==pwd)).any():
            st.success("Login Successful")
            st.switch_page("pages/dashboard.py")
        else:
            st.error("Invalid Credentials")