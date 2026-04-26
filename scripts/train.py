import os
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, confusion_matrix, roc_curve
from PIL import Image
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
import json

def load_data(base_path="dataset", img_size=(224, 224)):
    X = []
    y = []
    
    auth_dir = os.path.join(base_path, "authentic")
    for f in os.listdir(auth_dir):
        if f.endswith(".png"):
            img = Image.open(os.path.join(auth_dir, f)).convert('RGB')
            img = img.resize(img_size)
            X.append(np.array(img))
            y.append(0)
            
    manip_dir = os.path.join(base_path, "manipulated")
    for f in os.listdir(manip_dir):
        if f.endswith(".png"):
            img = Image.open(os.path.join(manip_dir, f)).convert('RGB')
            img = img.resize(img_size)
            X.append(np.array(img))
            y.append(1)
            
    X = np.array(X) / 255.0
    y = np.array(y)
    
    idx = np.random.permutation(len(X))
    X, y = X[idx], y[idx]
    
    return X, y

def plot_confusion_matrix(y_true, y_pred, title, filename):
    cm = confusion_matrix(y_true, (y_pred > 0.5).astype(int))
    plt.figure(figsize=(6,5))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=['Authentic', 'Manipulated'], yticklabels=['Authentic', 'Manipulated'])
    plt.title(title)
    plt.ylabel('True Label')
    plt.xlabel('Predicted Label')
    plt.savefig(filename)
    plt.close()

def plot_roc_curve(y_true, y_pred_prob, title, filename):
    fpr, tpr, _ = roc_curve(y_true, y_pred_prob)
    auc = roc_auc_score(y_true, y_pred_prob)
    plt.figure(figsize=(6,5))
    plt.plot(fpr, tpr, label=f'ROC curve (area = {auc:.2f})')
    plt.plot([0, 1], [0, 1], 'k--')
    plt.xlim([0.0, 1.0])
    plt.ylim([0.0, 1.05])
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title(title)
    plt.legend(loc="lower right")
    plt.savefig(filename)
    plt.close()

def main():
    print("Loading data (224x224)...")
    X, y = load_data()
    
    split_idx = int(0.8 * len(X))
    X_train, X_test = X[:split_idx], X[split_idx:]
    y_train, y_test = y[:split_idx], y[split_idx:]
    
    os.makedirs("models", exist_ok=True)
    os.makedirs("results", exist_ok=True)
    
    results = {}
    
    # --- Random Forest ---
    print("Training Random Forest Baseline...")
    X_train_rf = X_train.reshape(X_train.shape[0], -1)
    X_test_rf = X_test.reshape(X_test.shape[0], -1)
    
    rf = RandomForestClassifier(n_estimators=100, random_state=42)
    rf.fit(X_train_rf, y_train)
    
    rf_pred_prob = rf.predict_proba(X_test_rf)[:, 1]
    rf_pred = (rf_pred_prob > 0.5).astype(int)
    
    results['RF'] = {
        'Accuracy': float(accuracy_score(y_test, rf_pred)),
        'Precision': float(precision_score(y_test, rf_pred)),
        'Recall': float(recall_score(y_test, rf_pred)),
        'F1': float(f1_score(y_test, rf_pred)),
        'ROC-AUC': float(roc_auc_score(y_test, rf_pred_prob))
    }
    
    plot_confusion_matrix(y_test, rf_pred, 'Random Forest Confusion Matrix', 'results/rf_cm.png')
    plot_roc_curve(y_test, rf_pred_prob, 'Random Forest ROC Curve', 'results/rf_roc.png')
    joblib.dump(rf, 'models/rf_model.pkl')
    
    # --- CNN with Augmentation ---
    print("Training CNN with Augmentation...")
    
    data_augmentation = tf.keras.Sequential([
        layers.RandomFlip("horizontal_and_vertical"),
        layers.RandomRotation(0.1),
    ])

    model = models.Sequential([
        layers.Input(shape=(224, 224, 3)),
        data_augmentation,
        layers.Conv2D(32, (3, 3), activation='relu'),
        layers.MaxPooling2D((2, 2)),
        layers.Conv2D(64, (3, 3), activation='relu'),
        layers.MaxPooling2D((2, 2)),
        layers.Conv2D(128, (3, 3), activation='relu'),
        layers.MaxPooling2D((2, 2)),
        layers.Flatten(),
        layers.Dense(128, activation='relu'),
        layers.Dropout(0.5),
        layers.Dense(1, activation='sigmoid')
    ])
    
    model.compile(optimizer='adam',
                  loss='binary_crossentropy',
                  metrics=['accuracy'])
                  
    early_stop = tf.keras.callbacks.EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True)
    
    history = model.fit(X_train, y_train, epochs=20, 
                        validation_split=0.2,
                        callbacks=[early_stop],
                        verbose=1)
                        
    cnn_pred_prob = model.predict(X_test).ravel()
    cnn_pred = (cnn_pred_prob > 0.5).astype(int)
    
    results['CNN'] = {
        'Accuracy': float(accuracy_score(y_test, cnn_pred)),
        'Precision': float(precision_score(y_test, cnn_pred)),
        'Recall': float(recall_score(y_test, cnn_pred)),
        'F1': float(f1_score(y_test, cnn_pred)),
        'ROC-AUC': float(roc_auc_score(y_test, cnn_pred_prob))
    }
    
    plot_confusion_matrix(y_test, cnn_pred, 'CNN Confusion Matrix', 'results/cnn_cm.png')
    plot_roc_curve(y_test, cnn_pred_prob, 'CNN ROC Curve', 'results/cnn_roc.png')
    model.save('models/cnn_model.keras')
    
    plt.figure(figsize=(10, 4))
    plt.subplot(1, 2, 1)
    plt.plot(history.history['accuracy'], label='accuracy')
    plt.plot(history.history['val_accuracy'], label = 'val_accuracy')
    plt.xlabel('Epoch')
    plt.ylabel('Accuracy')
    plt.ylim([0, 1])
    plt.legend(loc='lower right')
    plt.subplot(1, 2, 2)
    plt.plot(history.history['loss'], label='loss')
    plt.plot(history.history['val_loss'], label = 'val_loss')
    plt.xlabel('Epoch')
    plt.ylabel('Loss')
    plt.legend(loc='upper right')
    plt.savefig('results/cnn_history.png')
    plt.close()
    
    with open('results/metrics.json', 'w') as f:
        json.dump(results, f, indent=4)
    print("All tasks completed.")

if __name__ == "__main__":
    main()
