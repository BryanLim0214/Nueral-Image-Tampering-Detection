# Image Tampering Detection for Media Forensics

**Project Authors:** Panhapiseth Lim, Halimat Popoola

This project builds a Convolutional Neural Network (CNN) and a Random Forest Baseline to detect whether digital images have been manipulated (e.g., through copy-move forgery or noise injection) for forensic triage purposes.

## Repository Contents

* `dataset/`: Contains the synthetic images used for training (authentic vs manipulated).
* `models/`: Contains the saved trained models (`rf_model.pkl` and `cnn_model.keras`).
* `results/`: Contains evaluation metrics, confusion matrices, and ROC-AUC curves.
* `app.py`: A Streamlit web application providing a step-by-step UI to explore the data, view evaluation results, and test the model live.
* `train.py`: The script used to train the models.
* `generate_data.py`: The script used to generate the mock dataset.
* `Report.md`: The research paper with findings.

## How to Install and Run the UI on a Different Computer

1. **Install Python:** Ensure you have Python 3.10+ installed on your system.
2. **Download this folder:** Copy this entire project directory to the target computer.
3. **Open a Terminal/Command Prompt:** Navigate into the project folder.
   ```bash
   cd path/to/Dr. Khan Final Project
   ```
4. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
5. **Run the Streamlit App:**
   ```bash
   streamlit run app.py
   ```
6. **View in Browser:** The command will output a Local URL (usually `http://localhost:8501`). Open this in your web browser to view the presentation and live demo.
