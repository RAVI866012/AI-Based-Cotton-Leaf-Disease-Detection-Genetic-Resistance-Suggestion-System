import streamlit as st
import tensorflow as tf
import numpy as np
import cv2
from PIL import Image
import pandas as pd
import os

st.title("📁 My Predictions")

# Load Model
model = tf.keras.models.load_model("model/cnn_model.keras")

classes = ['bacterial_blight','curl_virus','fusarium_wilt','healthy']

uploaded_file = st.file_uploader("Upload Leaf Image", type=["jpg","png","jpeg"])

if uploaded_file is not None:

    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Leaf", use_container_width=True)

    img = np.array(image)
    img = cv2.resize(img,(224,224))
    img = img/255.0
    img = np.reshape(img,(1,224,224,3))

    prediction = model.predict(img)

    disease = classes[np.argmax(prediction)]
    confidence = np.max(prediction)*100

    st.success(f"Predicted Disease: {disease}")
    st.info(f"Confidence: {confidence:.2f}%")

    # ⭐ Save Prediction History
    data = {
        "disease":[disease],
        "confidence":[confidence]
    }

    df_new = pd.DataFrame(data)

    if os.path.exists("predictions.csv"):
        df_old = pd.read_csv("predictions.csv")
        df_final = pd.concat([df_old,df_new])
    else:
        df_final = df_new

    df_final.to_csv("predictions.csv",index=False)

    st.write("✅ Prediction Saved")

# ⭐ Show History Table
if os.path.exists("predictions.csv"):
    st.subheader("Prediction History")
    history = pd.read_csv("predictions.csv")
    st.dataframe(history)