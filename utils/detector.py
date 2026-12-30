from ultralytics import YOLO
import cv2
import os

from config import MODEL_PATH

model = YOLO(MODEL_PATH)


def detect_image(image_path, result_folder):

    results = model(image_path)

    result = results[0]

    plotted = result.plot()

    filename = os.path.basename(image_path)

    result_filename = "result_" + filename

    result_path = os.path.join(result_folder, result_filename)

    cv2.imwrite(result_path, plotted)

    prediction = {
        "driver_with_helmet": 0,
        "passenger_with_helmet": 0,
        "driver_without_helmet": 0,
        "passenger_without_helmet": 0,
        "driver": 0,
        "passenger": 0,
        "bike": 0,
        "helmet_total": 0,
        "no_helmet_total": 0,
        "confidence": 0
    }

    confidences = []

    for box in result.boxes:

        cls = int(box.cls[0])

        conf = float(box.conf[0])

        name = model.names[cls]

        confidences.append(conf)

        if name == "driver_with_helmet":
            prediction["driver_with_helmet"] += 1

        elif name == "passenger_with_helmet":
            prediction["passenger_with_helmet"] += 1

        elif name == "driver_without_helmet":
            prediction["driver_without_helmet"] += 1

        elif name == "passenger_without_helmet":
            prediction["passenger_without_helmet"] += 1

        elif name == "driver":
            prediction["driver"] += 1

        elif name == "passenger":
            prediction["passenger"] += 1

        elif name == "bike":
            prediction["bike"] += 1

    prediction["helmet_total"] = (
        prediction["driver_with_helmet"] +
        prediction["passenger_with_helmet"]
    )

    prediction["no_helmet_total"] = (
        prediction["driver_without_helmet"] +
        prediction["passenger_without_helmet"]
    )

    if confidences:
        prediction["confidence"] = round(
            sum(confidences) / len(confidences) * 100,
            2
        )

    return result_filename, prediction