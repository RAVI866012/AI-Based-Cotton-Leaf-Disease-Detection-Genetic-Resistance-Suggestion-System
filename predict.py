import tensorflow as tf
import numpy as np
import cv2
import sys

classes = ['bacterial_blight','curl_virus','fusarium_wilt','healthy']

def predict_leaf(image_path):

    model = tf.keras.models.load_model("model/cnn_model.keras")

    img = cv2.imread(image_path)

    if img is None:
        print("Image not found")
        return None

    img = cv2.resize(img,(224,224))
    img = img/255.0
    img = np.reshape(img,(1,224,224,3))

    pred = model.predict(img)

    disease = classes[np.argmax(pred)]

    print("\nPrediction Probabilities:", pred)
    print("\nPredicted Disease:", disease)

    return disease


if __name__ == "__main__":
    image_path = "D:\\7th semeter notes\\projects\\genitics\\archive (3)\\Cotton Disease\\test\\fresh cotton leaf\\d (396).jpg"
    predict_leaf(image_path)