# Blade Defect Detection with YOLOv8

This project trains a YOLOv8 model to detect defects in aircraft engine blades using a custom dataset. It is designed to support automated visual inspection pipelines in aerospace maintenance.

## Features

- Blade defect detection using YOLOv8
- Trainable on any custom labeled dataset
- Configurable training parameters (epochs, batch size, image size)
- CPU and GPU support
- Results saved automatically per training run

## Requirements

- Python 3.8+
- Ultralytics
- CUDA-capable GPU (optional, for faster training)

## Installation

1. Clone this repository:

git clone https://github.com/Meera3lii/blade-defect-detection.git
cd blade-defect-detection

2. Install the required packages:

pip install ultralytics

## Usage

1. Prepare your dataset and create a `data.yaml` file
2. Open `train_blade_defect.py` and update the dataset path:

data="path/to/your/data.yaml"

3. Run the training:

python train_blade_defect.py

4. Results will be saved in the `runs_blades/blade_defect_training/` folder

## Training Configuration

| Parameter | Value |
|-----------|-------|
| Model | YOLOv8n |
| Image Size | 512 |
| Epochs | 50 |
| Batch Size | 4 |
| Device | CPU |

## Dataset
This project was developed using a custom blade defect dataset. You can use any dataset in YOLO format with a valid `data.yaml` file.