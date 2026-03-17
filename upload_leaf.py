import streamlit as st
import tensorflow as tf
import numpy as np
import cv2
from PIL import Image

model = tf.keras.models.load_model("model/cnn_model.keras")
classes = ['bacterial_blight','curl_virus','fusarium_wilt','healthy']

st.title("🌱 Upload Leaf")

file = st.file_uploader("Upload Image")

if file:
    img = Image.open(file)
    st.image(img)

    arr = np.array(img)
    arr = cv2.resize(arr,(224,224))/255.0
    arr = arr.reshape(1,224,224,3)

    pred = model.predict(arr)
    disease = classes[np.argmax(pred)]

    st.success(f"Disease Detected: {disease}")

    st.page_link("pages/success.py",label="Go to Success Page")