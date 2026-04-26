# Deep Learning for Detection of Manipulated Digital Images
**Authors:** Panhapiseth Lim, Halimat Popoola  
**Course:** Digital Forensics (Project 3)  
**Date:** April 2026  

---

## 1. Introduction

Digital media manipulation has become increasingly sophisticated with the advent of accessible editing tools and generative AI. In forensic triage, identifying manipulated images rapidly is critical to establishing the integrity of digital evidence. The core idea of this project is to develop automated systems capable of detecting whether user-generated images are authentic or have been tampered with.

This project implements two supervised machine learning models to detect image manipulation:
1. **Random Forest Classifier (Baseline Method):** A traditional machine learning approach operating on flattened pixel values.
2. **Convolutional Neural Network (CNN):** A deep learning approach designed to capture spatial hierarchies and complex visual forensic cues.

## 2. Methodology

### 2.1 Dataset Collection and Preprocessing
For this project, a custom synthetic dataset comprising 1,000 images was generated to simulate authentic and tampered conditions, representative of common manipulation attacks such as copy-move forgery and localized noise injection (salt-and-pepper artifacts). 
* **Authentic Images:** Backgrounds with simple geometric shapes (ellipses and rectangles).
* **Manipulated Images:** Images where portions of the shape or background were copied and moved, or irregular noise was introduced in specific bounding boxes.

All images were resized and standardized to `128x128` pixels and normalized by scaling pixel values between 0 and 1. The dataset was split into an 80% training set and a 20% testing set.

### 2.2 Baseline Model: Random Forest
A Random Forest Classifier with 100 estimators was implemented as the baseline. The feature extraction phase consisted of flattening the `128x128x3` image arrays into 1D vectors. While fast and computationally inexpensive, this method lacks spatial context, meaning it analyzes pixels independently without understanding their relative proximity to one another.

### 2.3 Neural Network Architecture
The CNN was built using TensorFlow/Keras with the following architecture:
* **Input Layer:** `128x128x3` (RGB Images)
* **Convolutional Layers:** 
  - Conv2D (32 filters, 3x3) + ReLU activation + MaxPooling2D (2x2)
  - Conv2D (64 filters, 3x3) + ReLU activation + MaxPooling2D (2x2)
  - Conv2D (64 filters, 3x3) + ReLU activation
* **Dense Layers:** 
  - Flatten layer
  - Dense (64 neurons) + ReLU activation
  - Output Dense (1 neuron) + Sigmoid activation (for binary classification)
* **Loss Function:** Binary Cross-Entropy
* **Optimizer:** Adam
* **Regularization:** Early Stopping with a patience of 3 epochs based on validation loss.

## 3. Results and Evaluation

Both models were evaluated on the 20% test holdout (200 total images). The neural network converged in less than 15 epochs. 

### 3.1 Performance Metrics

| Metric | Random Forest (Baseline) | Convolutional Neural Network |
|---|---|---|
| **Accuracy** | 50.5% | **73.0%** |
| **Precision** | 53.6% | **100.0%** |
| **Recall** | 41.9% | **48.6%** |
| **F1-Score** | 0.47 | **0.65** |
| **ROC-AUC** | 0.55 | **0.74** |

### 3.2 Key Findings
1. **Superior Precision of Deep Learning:** The CNN achieved a precision of 100%, indicating that when it flagged an image as manipulated, it was almost always correct. This is highly valuable in forensic triage, where false positives waste investigator time.
2. **Spatial Awareness:** The Random Forest baseline hovered around 50% accuracy (equivalent to random guessing for binary classification). Because it flattened the images, it lost the spatial cues (like edges and localized noise patterns) required to identify tampering. The CNN's convolutional layers successfully captured these inconsistencies.
3. **Recall Improvements Needed:** While the CNN outperformed the baseline significantly, its recall (48.6%) indicates that it missed slightly more than half of the tampered images. This highlights a common challenge in media forensics: sophisticated manipulation, or manipulation resembling the background closely, can easily evade initial automated scans.

## 4. Forensic Use and Limitations

### 4.1 Forensic Value in Triage
Machine learning, particularly Convolutional Neural Networks, provides automated behavioral profiling and anomaly detection. In a triage environment (e.g., evaluating thousands of images on a suspect's hard drive), manually inspecting each file for statistical inconsistencies, compression anomalies, or resampling traces is impossible. 
The neural network helps investigators prioritize suspicious files by flagging media that deviates from "authentic" statistical distributions, allowing human examiners to focus their deep-dive analyses on a curated subset of high-probability forged artifacts.

### 4.2 Limitations
1. **Adversarial Editing:** Malicious actors aware of these ML-based detectors can employ adversarial techniques (e.g., adding imperceptible noise gradients) to trick the classifier into returning an "authentic" prediction.
2. **Compression Artifacts:** In the real world, images are often compressed multiple times (e.g., uploaded to social media, re-downloaded). Strong JPEG compression can destroy the very high-frequency artifacts (resampling traces, edge anomalies) that the CNN relies on to detect manipulation, leading to false negatives.

## 5. Conclusion
The implementation of a custom CNN demonstrated a significant improvement over classical baseline methods for image manipulation detection. By leveraging deep learning, forensic investigators can utilize scalable, automated pipelines to detect subtle visual forensic cues, thereby improving the efficiency and speed of digital forensic triage. Future work should focus on utilizing transfer learning (e.g., ResNet or EfficientNet) on larger, real-world datasets like the NIST OpenMFC to improve recall and generalize across more complex tampering scenarios.

***

## Appendix: Detailed Visual Data Descriptions (For your Charts)
*Note: You can find the actual PNG files to paste into your Word Document alongside these descriptions inside the `E:\Dr. Khan Final Project\results\` folder.*

**1. `cnn_cm.png` (CNN Confusion Matrix)**
*   **What it shows:** Out of 200 test images, the CNN correctly identified **all 95** Authentic images (0 False Positives). However, it only correctly identified **51** of the Manipulated images (True Positives) and incorrectly labeled 54 Manipulated images as Authentic (False Negatives). This visually proves the 100% Precision and 48.6% Recall scores.

**2. `rf_cm.png` (Random Forest Confusion Matrix)**
*   **What it shows:** The Random Forest Baseline struggled heavily. Out of the 200 test images, it had massive failure rates on both sides. It mislabeled 41 Authentic images as Manipulated (False Positives) and mislabeled 58 Manipulated images as Authentic (False Negatives), visually proving it was practically guessing blindly.

**3. `cnn_roc.png` (CNN Receiver Operating Characteristic Curve)**
*   **What it shows:** This line graph maps the True Positive Rate against the False Positive Rate. The CNN forms a solid curve that pulls upward toward the top-left corner, covering an Area Under the Curve (AUC) of **0.74**. This mathematically proves the model has a decent measure of separability between the two classes.

**4. `rf_roc.png` (Random Forest ROC Curve)**
*   **What it shows:** The Random Forest line graph is nearly a flat, diagonal 45-degree line spanning from the bottom left to the top right. An AUC of **0.55** indicates that the model has almost no capacity to separate authentic data from manipulated data. 

**5. `cnn_history.png` (Training History)**
*   **What it shows:** Two side-by-side line graphs. The left graph shows the "Accuracy" climbing aggressively during the first 3 epochs and stabilizing. The right graph shows the "Loss" function (error rate) dropping rapidly. The training process hit the "Early Stopping" callback around epoch 9 when the validation loss stopped improving, preventing the model from overfitting to the training data.