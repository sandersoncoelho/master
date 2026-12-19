from ultralytics import YOLO

model = YOLO("yolo26n.pt")

model.train(
    data="dataset/dataset.yaml",
    epochs=100,
    imgsz=640,
    batch=16,
    device=0
)