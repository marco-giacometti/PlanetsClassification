# 🪐 Image Classification of Solar System Planets and the Moon with CNN

A Convolutional Neural Network (CNN) trained to classify images of the planets of the Solar System and the Moon.

---

## 📋 Overview

This project implements a CNN using TensorFlow/Keras to perform multi-class image classification across 10 celestial bodies. The model is trained on RGB images resized to **144×256 pixels** and learns to distinguish between the planets of the Solar System and the Moon.

---

## 📦 Dataset

The dataset used to train and evaluate the model is the **Planets and Moons Dataset – AI in Space**, publicly available on Kaggle:

🔗 [https://www.kaggle.com/datasets/emirhanai/planets-and-moons-dataset-ai-in-space](https://www.kaggle.com/datasets/emirhanai/planets-and-moons-dataset-ai-in-space)

Download the dataset and place it in a folder named `Data/` in the project root directory, organized as one subdirectory per class (standard Keras `image_dataset_from_directory` format).

---

## 🧠 Model Architecture

The CNN is built using the Keras functional API and consists of:

- **Input** — 144×256×3 RGB images
- **Conv Block 1** — Conv2D(16) → BatchNorm → ReLU → Conv2D(32) → BatchNorm → ReLU → MaxPooling2D
- **Conv Block 2** — Conv2D(16) → BatchNorm → ReLU → Conv2D(32) → BatchNorm → ReLU → MaxPooling2D
- **Conv Block 3** — Conv2D(1) → BatchNorm → ReLU
- **Dense Layers** — Flatten → Dense(100, ReLU) → Dense(10, Softmax)

All convolutional layers use `use_bias=False` in combination with Batch Normalization.

---

## ⚙️ Training

| Parameter        | Value                    |
|------------------|--------------------------|
| Optimizer        | Adam (lr = 0.001)        |
| Loss function    | Categorical Crossentropy |
| Metrics          | Accuracy, Precision      |
| Epochs           | 10                       |
| Batch size       | 10                       |
| Train/test split | 70% / 30% (stratified)   |

Pixel values are normalized to the **[0, 1]** range before training.

---

## 🗂️ Project Structure

```
.
├── Data/                      # Dataset directory (download from Kaggle)
│   ├── Mercury/
│   ├── Venus/
│   ├── Earth/
│   └── ...
├── PlanetEncode.py            # Utility to decode label indices to planet names
├── PlanetsClassification.ipynb  # Main notebook
└── README.md
```

---

## 🚀 Getting Started

1. **Clone the repository**
   ```bash
   git clone <repo-url>
   cd <repo-folder>
   ```

2. **Install dependencies**
   ```bash
   pip install numpy pandas tensorflow scikit-learn matplotlib
   ```

3. **Download the dataset** from [Kaggle](https://www.kaggle.com/datasets/emirhanai/planets-and-moons-dataset-ai-in-space) and extract it into the `Data/` directory.

4. **Run the notebook**
   ```bash
   jupyter notebook PlanetsClassification.ipynb
   ```

---

## 📊 Evaluation

After training, the model is evaluated on the test set, reporting:
- **Test Loss**
- **Test Accuracy**
- **Test Precision**

A random sample from the test set is also visualized with its predicted label as a quick sanity check.

---

## 📄 License

This project is for educational and research purposes. Please refer to the [Kaggle dataset page](https://www.kaggle.com/datasets/emirhanai/planets-and-moons-dataset-ai-in-space) for dataset-specific licensing terms.
