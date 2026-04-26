Project 1: Insider Threat Detection for Forensic Triage (Samantha Anaya & Osorachukwu Ayozie)

Title
Neural Insider Threat Detection and Monitoring for Digital Forensic Triage

Core idea
Build a model that detects whether user behavior inside an organization is normal, suspicious, or potentially malicious, so investigators can quickly flag insider-risk activity for forensic review.

Training data link
Use the CERT Insider Threat Test Dataset from Carnegie Mellon University / SEI. SEI describes it as a collection of synthetic insider-threat datasets containing both background user activity and malicious actor activity.  (You can also try: https://www.kaggle.com/datasets/jimohyusuf/cybercrime-forensic-dataset)

Student task
Train:

one classical ML baseline, such as Random Forest, XGBoost, or Isolation Forest
one neural network, such as a fully connected feed-forward network (MLP) or an autoencoder
Recommended workflow

Download the CERT Insider Threat dataset.
Select relevant activity sources such as logon, email, file, device, and web activity.
Convert user activity into daily, weekly, or session-based feature vectors.
Split into train, validation, and test sets.
Train a baseline ML model for insider-threat or anomaly detection.
Train a neural network on the same features.
Compare accuracy, precision, recall, F1, ROC-AUC, and false-negative rate.
Discuss forensic use: how the model helps investigators prioritize suspicious employees, accounts, or sessions during triage.
Role of machine learning in this project
Machine learning provides automatic behavioral profiling and anomaly detection, helping investigators identify users whose activity differs significantly from normal organizational patterns.

Role of the neural network in this project
The neural network learns complex temporal and behavioral relationships across user actions, making it useful for detecting subtle insider-threat patterns that simple rules may miss.

How to create the neural network

Input layer size = number of engineered user-behavior features
Hidden layers = 2 to 4 dense layers
Example: 256 → 128 → 64 neurons
Activation = ReLU
Output:
1 neuron with sigmoid for binary insider-threat detection
or softmax for multi-class behavior classification
Loss:
binary cross-entropy for binary classification
categorical cross-entropy for multi-class classification
Optimizer = Adam
Regularization = dropout and early stopping
How long to train

Start with 20 to 50 epochs
Use early stopping with patience 5
Stop when validation loss stops improving
For a baseline ML system, do 5-fold cross-validation or a small hyperparameter search
 

Project 2: Network Forensics Attack Detection

(Natalia Cardona Sanchez, Steele Choate, Amanda Tijerina)

Title
Neural Network Intrusion Detection for Digital Network Forensics

Core idea
Use captured network-flow features to identify malicious traffic and support incident reconstruction.

Training data link
Use either:

CIC-IDS2017, an intrusion-detection evaluation dataset from the Canadian Institute for Cybersecurity
or CICIoT2023, which documents 33 attack scenarios and was explicitly used to evaluate machine-learning and deep-learning models for malicious vs. benign IoT traffic.
(You can also try: https://www.kaggle.com/datasets/jimohyusuf/cybercrime-forensic-dataset)

 

Student task
Classify traffic as:

benign vs malicious, or
multi-class attack type classification
Recommended workflow

Download a CSV feature set from CIC-IDS2017 or CICIoT2023.
Clean missing values and encode labels.
Normalize numerical features.
Train a classical ML model such as Random Forest.
Train a neural network on the same features.
Evaluate confusion matrix, macro F1, precision, recall, and false alarms.
Explain how the output supports forensic attribution and timeline reconstruction.
Role of machine learning in this project
Machine learning detects patterns of attack behavior in traffic metadata, helping investigators identify compromised sessions faster than manual packet review alone.

Role of the neural network in this project
The neural network models complex relationships among network-flow features and can improve attack-pattern detection for multi-class tasks.

How to create the neural network

Input = normalized flow features
Hidden layers = 3 dense layers, for example 128 → 64 → 32
Activation = ReLU
Output:
sigmoid for binary classification
softmax for multi-class classification
Loss:
binary cross-entropy for binary
categorical cross-entropy for multi-class
Optimizer = Adam
How long to train

15 to 40 epochs
Batch size 64 or 128
Use early stopping on validation F1 or validation loss
For classical ML, compare 2 or 3 models and report the best one
 

Project 3: Image Tampering Detection for Media Forensics

(Panhapiseth Lim, Halimat Popoola)

Title
Deep Learning for Detection of Manipulated Digital Images

Core idea
Detect whether an image has been tampered with, and optionally localize suspicious regions.

Training data link
Use the NIST Open Media Forensics Challenge (OpenMFC) evaluation datasets. NIST describes OpenMFC as an open evaluation series for image and video forensics, and its dataset portal provides releasable evaluation datasets and a user guide.

You can also try:

(You can also try: https://www.kaggle.com/datasets/jimohyusuf/cybercrime-forensic-dataset)

 

Student task
Choose one of:

binary classification: authentic vs manipulated
region localization: detect forged regions if labels allow
Recommended workflow

Download an allowed subset from OpenMFC.
Resize images and standardize input size.
Train a CNN such as a small custom CNN or transfer learning with ResNet/EfficientNet.
Train a baseline classical method using handcrafted image features if desired.
Report accuracy, precision, recall, F1, and ROC-AUC.
For localization, include IoU or pixel-level accuracy if ground truth is available.
Discuss forensic value and limitations, especially adversarial editing and compression artifacts.
Role of machine learning in this project
Machine learning helps identify statistical inconsistencies introduced by manipulation, supporting automated media screening.

Role of the neural network in this project
A CNN learns visual forensic cues such as compression inconsistencies, resampling traces, edge artifacts, and semantic anomalies directly from pixels.

How to create the neural network

Input images, for example 224×224
Start with transfer learning:
pretrained CNN backbone
replace final layer with binary or multi-class head
Loss = binary cross-entropy or categorical cross-entropy
Optimizer = Adam
Data augmentation = flips, slight crops, brightness changes
How long to train

10 to 30 epochs for transfer learning
30 to 60 epochs for a small custom CNN
Use early stopping and save the best validation model