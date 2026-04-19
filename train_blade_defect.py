from ultralytics import YOLO

def main():
    model = YOLO("yolov8n.pt")
    model.train(
        data="path/to/your/data.yaml",  # Update this to your dataset path
        imgsz=512,
        epochs=50,
        batch=4,
        device="cpu",
        project="runs_blades",
        name="blade_defect_training"
    )

if __name__ == "__main__":
    main()