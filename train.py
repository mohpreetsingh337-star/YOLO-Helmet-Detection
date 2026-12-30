from ultralytics import YOLO

model = YOLO("yolo11n.pt")

model.train(
    data="archive (1)/data/data.yaml",
    epochs=30,
    imgsz=640,
    batch=8,
    workers=2,
    save_period=1,
    project="Helmet_Project",
    name="Helmet_Detection"
)