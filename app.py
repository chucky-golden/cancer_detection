import os
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'

import uuid
from flask import Flask, render_template, jsonify, request
import numpy as np
import cv2
import tensorflow as tf


app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

model = tf.keras.models.load_model("model/skin_cancer_model.h5")


def prepare_image(path):

    img = cv2.imread(path)
    img = cv2.resize(img, (224,224))
    img = img / 255.0
    img = np.reshape(img,(1,224,224,3))

    return img


def highlight_lesion(path):

    img = cv2.imread(path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    blur = cv2.GaussianBlur(gray,(5,5),0)

    _, thresh = cv2.threshold(blur,60,255,cv2.THRESH_BINARY_INV)

    contours,_ = cv2.findContours(thresh,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)

    for c in contours:

        if cv2.contourArea(c) > 500:

            x,y,w,h = cv2.boundingRect(c)
            cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),2)

    filename = str(uuid.uuid4()) + "_highlighted.jpg"
    highlighted_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)

    cv2.imwrite(highlighted_path, img)

    return highlighted_path


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    file = request.files["image"]

    # generate unique filename
    filename = str(uuid.uuid4()) + ".jpg"

    path = os.path.join(app.config["UPLOAD_FOLDER"], filename)

    file.save(path)

    img = prepare_image(path)

    predictions = model.predict(img)[0]

    classes = ['akiec','bcc','bkl','df','nv','vasc','mel']

    class_index = predictions.argmax()

    predicted_class = classes[class_index]

    probability = float(predictions[class_index]) * 100


    cancer_classes = ['mel','bcc','akiec']

    if predicted_class in cancer_classes:
        result = "Cancerous"
    else:
        result = "Non-Cancerous"


    confidence = probability

    highlighted = highlight_lesion(path)


    return render_template(
        "index.html",
        image=path,
        highlighted=highlighted,
        result=result,
        probability=round(probability,2),
        confidence=round(confidence,2),
        lesion_type=predicted_class.upper()
    )
    

if __name__ == "__main__":
    app.run(debug=True)