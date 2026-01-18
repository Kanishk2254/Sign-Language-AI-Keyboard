# 🤟 AI Sign Language Virtual Keyboard

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Hand_Tracking-orange?style=for-the-badge&logo=google)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer_Vision-green?style=for-the-badge&logo=opencv)
![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)

A robust, real-time **AI Virtual Keyboard** that translates American Sign Language (ASL) gestures into text and speech. 

Unlike basic detection scripts, this project features an **"Action Lock" stability algorithm** that mimics the typing experience of a real keyboard—preventing character spamming and ensuring accuracy.

## ✨ Key Features

- **🧠 Random Forest Classification:** High-speed recognition trained on 21 hand landmarks (not just pixels), ensuring independence from background noise or lighting.
- **🔒 Action Lock Mechanism:** A smart buffer that requires a gesture to be held for **2 seconds** (visualized by a progress bar) before typing. It "locks" the key until the hand moves, preventing accidental double-typing.
- **🛠️ Smart Editing:**
  - **SPACE:** Mapped to a custom gesture (e.g., Thumbs Up).
  - **DELETE:** Mapped to a custom gesture (e.g., Thumbs Down/Open Palm) to backspace errors.
- **🗣️ Text-to-Speech:** Vocalizes your sentence instantly using `pyttsx3`.
- **💾 Data Persistence:** The collection script uses "Append Mode," allowing you to add new gestures to your dataset without overwriting previous work.

## ⚙️ Installation

**⚠️ Important:** MediaPipe currently requires **Python 3.11** or lower (Python 3.13 is not yet supported).

1.  **Clone the Repository**
    ```bash
    git clone [https://github.com/Kanishk2254/Sign-Language-AI-Keyboard.git](https://github.com/Kanishk2254/Sign-Language-AI-Keyboard.git)
    cd Sign-Language-AI-Keyboard
    ```

2.  **Create a Virtual Environment (Recommended)**
    ```bash
    # Windows
    py -3.11 -m venv venv
    venv\Scripts\activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```
    *Note: This installs specific "Golden Versions" of MediaPipe and Protobuf to prevent crashes.*

## 🚀 Usage

### 1. Run the Keyboard App
Start the main application:
```bash
python main.py
```
* Hold a sign: Watch the green progress bar at the top.
* Type: Once the bar fills, the letter is added.
* Speak: Press Spacebar on your physical keyboard to hear the sentence.
      
### 2. Train Your Own Gestures (Optional)
The project comes with a pre-trained model (`model.p`), but you can add your own signs (e.g., "Hello", "Thanks", or numbers).

1.  **Collect Data:**
    ```bash
    python collect_data.py
    ```
    * Press **A-Z** to save letter samples.
    * Press **1** to save "SPACE" samples.
    * Press **2** to save "DELETE" samples.
    * *The script automatically loads existing data so you don't lose progress.*

2.  **Re-Train the Model:**
    ```bash
    python train_model.py
    ```
    * This will update `model.p` with your new data.

## 🛠️ Troubleshooting

**"AttributeError: module 'mediapipe' has no attribute 'solutions'"**
* **Cause:** This usually happens if you are using Python 3.12+ or an incompatible Protobuf version.
* **Fix:** Ensure you are using Python 3.11 and run:
    ```bash
    pip uninstall protobuf
    pip install protobuf==3.20.3
    ```

**"Dll load failed" or Camera doesn't open**
* **Cause:** Missing Windows C++ libraries.
* **Fix:** Install the [Visual C++ Redistributable](https://aka.ms/vs/17/release/vc_redist.x64.exe).

## 🤝 Contributing
Contributions are welcome! If you want to add dynamic gesture recognition (motion-based signs like 'J' or 'Z'), feel free to fork the repo and submit a PR.

## 📜 License
This project is open-source and available under the MIT License.

## 📬 Connect with Me

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/kanishk-mahajan-95009b303/)

Created by **Kanishk Mahajan** 
