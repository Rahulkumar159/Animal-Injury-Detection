from flask import Flask, request, jsonify
from ultralytics import YOLO
import cv2
import numpy as np

app = Flask(__name__)

# Load YOLOv8 model (pretrained or your trained version)
model = YOLO("model/yolov8n.pt")

@app.route('/')
def home():
    return "✅ Animal Injury Detection API Running!"

@app.route('/detect', methods=['POST'])
def detect_injury():
    file = request.files['file']
    img_array = np.frombuffer(file.read(), np.uint8)
    img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)

    results = model(img)

    response = []
    for r in results:
        for box in r.boxes:
            response.append({
                "class": model.names[int(box.cls)],
                "confidence": float(box.conf),
                "bbox": box.xyxy.tolist()
            })
    return jsonify(response)

if __name__ == "__main__":
    app.run(debug=True)
