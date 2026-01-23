# 🤖 SignifyAI - Gesture Recognition & Translation System

**SignifyAI** is an intelligent gesture recognition application that uses artificial intelligence to detect hand gestures and convert them into meaningful text. Perfect for real-time communication, accessibility, and interactive experiences!

---

## 📋 Table of Contents

- [Project Overview](#project-overview)
- [Key Features](#key-features)
- [Tech Stack](#tech-stack)
- [System Requirements](#system-requirements)
- [Installation Guide](#installation-guide)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [How It Works](#how-it-works)
- [Supported Gestures](#supported-gestures)
- [API Endpoints](#api-endpoints)
- [Contributing](#contributing)
- [License](#license)

---

## 🎯 Project Overview

SignifyAI bridges the gap between hand gestures and meaningful text output using cutting-edge AI and computer vision. The application features:

- **Real-time gesture detection** from webcam feed
- **Intelligent text generation** with grammar correction
- **Interactive web interface** for seamless user experience
- **Machine learning model** trained on diverse gesture datasets
- **Full-stack architecture** with Python backend and React frontend

This project is ideal for accessibility applications, non-verbal communication, sign language translation, and interactive AI systems.

---

## ✨ Key Features

### 🎥 Real-time Gesture Recognition

- Processes live webcam feed frame-by-frame
- Utilizes MediaPipe for precise hand landmark detection
- Supports recognition with up to 2 hands simultaneously
- Achieves high accuracy with 70% detection confidence threshold

### 📝 Intelligent Text Processing

- Automatically converts gesture sequences into coherent sentences
- Built-in grammar correction and sentence formatting
- Maintains conversation context with token management
- Supports 24 different gesture classes

### 🎨 Modern User Interface

- Clean, responsive React-based frontend
- Real-time video feed display with overlay capabilities
- Interactive control buttons (Start/Stop, Clear)
- Seamless integration with backend API

### 🧠 AI-Powered Processing

- Trained machine learning model using scikit-learn
- Hand landmark feature extraction via MediaPipe
- Robust gesture classification with cooldown mechanisms
- Grammar correction for natural language output

---

## 💻 Tech Stack

### Backend

- **Language:** Python 3.8+ (3.8, 3.9, 3.10, 3.11)
- **Framework:** Flask
- **Computer Vision:** OpenCV, MediaPipe
- **Machine Learning:** scikit-learn (joblib)
- **Cross-Origin:** Flask-CORS

### Frontend

- **Framework:** React 19.2.3
- **Styling:** CSS3
- **Build Tool:** Create React App (react-scripts 5.0.1)

### Key Dependencies

```
Backend:
- mediapipe==0.10.14 (Hand gesture detection)
- numpy==2.2.6 (Numerical computations)
- opencv-python==4.12.0.88 (Video processing)
- Flask (Web server)
- Flask-CORS (Cross-origin requests)

Frontend:
- react==19.2.3
- react-dom==19.2.3
- react-scripts==5.0.1
```

---

## 📦 System Requirements

### Minimum Requirements

- **OS:** Windows, macOS, or Linux
- **Python:** Version 3.8, 3.9, 3.10, or 3.11 (⚠️ _Not compatible with Python 3.12+_)
- **Node.js:** 14.x or higher
- **npm:** 6.x or higher
- **Webcam:** USB or integrated camera required
- **RAM:** Minimum 4GB (8GB recommended)
- **Processor:** Multi-core processor recommended

### Important Note

⚠️ **MediaPipe Compatibility:** This project is limited to Python 3.11 and below. MediaPipe does not officially support Python 3.12 or later versions.

---

## 🚀 Installation Guide

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd SignifyAI
```

### Step 2: Set Up the Backend

#### 2.1 Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 2.2 Install Python Dependencies

```bash
cd backend
pip install --upgrade pip
pip install -r requirements.txt
```

**Note:** Ensure your Python version is 3.8-3.11. You can verify with:

```bash
python --version
```

### Step 3: Set Up the Frontend

#### 3.1 Install Node Dependencies

```bash
cd frontend
npm install
```

#### 3.2 Verify Installation

```bash
npm list react
```

### Step 4: Prepare the Model Files

Ensure the following model files exist in the `backend/models/` directory:

- `gesture_model.pkl` - Trained gesture classifier
- `label_encoder.pkl` - Label encoder for gesture classes

If these files don't exist, you'll need to train them first (see "Getting Started" section).

---

## 📁 Project Structure

```
SignifyAI/
├── README.md                      # Project documentation
├── backend/                       # Python Flask backend
│   ├── requirements.txt          # Python dependencies
│   ├── server.py                 # Flask application & API endpoints
│   ├── dataset/
│   │   └── gestures.csv         # Training dataset with gesture samples
│   ├── gesture_detection/
│   │   ├── __pycache__/         # Python cache files
│   │   ├── capture.py           # Webcam capture utility
│   │   ├── detect_core.py       # Core gesture detection & ML logic
│   │   └── train.py             # Model training script
│   └── models/                   # Trained ML models
│       ├── gesture_model.pkl    # Trained classifier
│       └── label_encoder.pkl    # Label encoding mapping
│
└── frontend/                      # React web application
    ├── package.json              # Node dependencies
    ├── README.md                # Frontend setup guide
    ├── public/
    │   ├── index.html           # HTML entry point
    │   ├── manifest.json        # PWA manifest
    │   └── robots.txt           # SEO robots file
    └── src/
        ├── App.jsx              # Main React component
        ├── index.js             # React entry point
        ├── index.css            # Global styles
        ├── reportWebVitals.js  # Performance monitoring
        ├── assets/
        │   └── images/         # UI images & icons
        ├── components/          # Reusable React components
        │   ├── Footer.jsx
        │   ├── HeroSection.jsx
        │   ├── Navbar.jsx
        │   └── SecondSection.jsx
        └── styles/              # Component-specific styles
            ├── Footer.css
            ├── HeroSection.css
            ├── Navbar.css
            └── SecondSection.css
```

---

## 🎬 Getting Started

### Step 1: Train the Gesture Model (If Not Already Done)

```bash
cd backend/gesture_detection
python train.py
```

This script will:

- Load gesture data from `dataset/gestures.csv`
- Extract hand landmarks using MediaPipe
- Train an ML classifier
- Save models to `backend/models/`

### Step 2: Start the Backend Server

```bash
cd backend
python server.py
```

Expected output:

```
 * Serving Flask app 'server'
 * Debug mode: off
WARNING: This is a development server. Do not use it in production.
 * Running on http://127.0.0.1:5000
```

**Keep this terminal open!** The backend must be running for the app to function.

### Step 3: Start the Frontend (New Terminal)

```bash
cd frontend
npm start
```

This will:

- Launch the React development server
- Automatically open `http://localhost:3000` in your browser
- Enable hot-reloading for development

### Step 4: Allow Webcam Access

When prompted, grant the application permission to access your webcam. This is essential for real-time gesture detection.

### Step 5: Use the Application

1. Click the **"Start Recognition"** button to begin gesture detection
2. Perform gestures in front of your webcam
3. Watch as the application converts gestures to text in real-time
4. Use the **"Clear"** button to reset the text
5. Click **"Stop"** when finished

---

## 🔍 How It Works

### Architecture Flow

```
Webcam Feed
    ↓
[OpenCV] - Capture video frames
    ↓
[MediaPipe] - Extract hand landmarks (21 points per hand)
    ↓
[Feature Processing] - Convert landmarks to feature vector
    ↓
[Trained ML Model] - Classify gesture type
    ↓
[Text Generation Engine] - Convert gesture sequence to sentence
    ↓
[Grammar Correction] - Format and correct output text
    ↓
Frontend Display - Show results to user
```

### Gesture Detection Process

1. **Frame Capture:** Backend captures frames from webcam at ~30 FPS
2. **Hand Detection:** MediaPipe identifies hand regions with 70% confidence threshold
3. **Landmark Extraction:** 21 hand keypoints extracted per detected hand
4. **Feature Normalization:** Hand landmarks normalized to handle scale/rotation
5. **Gesture Classification:** ML model predicts gesture class from features
6. **Stability Check:** Requires 7+ consecutive frames with same gesture (debouncing)
7. **Cooldown Mechanism:** 15-frame cooldown prevents repeated detection of same gesture
8. **Token Accumulation:** Recognized gestures accumulated into token sequence
9. **Sentence Generation:** Grammar rules convert token sequence to natural sentence
10. **Display:** Final formatted text sent to frontend via API

### Grammar Correction Examples

The system applies intelligent grammar rules:

- `["hello", "friend"]` → `["Hello,", "friend."]`
- `["my", "friend"]` → `["My", "friend."]`
- `["i", "need", "water"]` → `["I", "need", "water."]`
- `["thank you"]` → `["Thank", "you."]`

---

## 🤚 Supported Gestures

# docs/sign-images

The system recognizes **24 different hand gestures**:

| Gesture        | Output Text      | Use Case            |
| -------------- | ---------------- | ------------------- |
| Hello          | "Hello"          | Greeting            |
| Yes            | "Yes"            | Affirmation         |
| No             | "No"             | Negation            |
| Thank You      | "Thank you"      | Gratitude           |
| Friend         | "friend"         | Relationship        |
| My             | "my"             | Possession          |
| Like           | "like"           | Preference          |
| Help           | "help"           | Request assistance  |
| Eat/Food/Drink | "eat/food/drink" | Sustenance          |
| Wait           | "wait"           | Patience request    |
| Welcome        | "Welcome"        | Greeting variant    |
| Good           | "good"           | Positive attribute  |
| You            | "you"            | Person reference    |
| I/Me           | "I"              | Self reference      |
| Need           | "need"           | Requirement         |
| Water          | "water"          | Specific item       |
| Who            | "who"            | Question - person   |
| Where          | "where"          | Question - location |
| Today          | "today"          | Time - current day  |
| Tomorrow       | "tomorrow"       | Time - next day     |
| Come           | "come"           | Action - approach   |
| Go             | "go"             | Action - departure  |

To add more gestures, collect training samples and retrain the model using `train.py`.

---

## 🔌 API Endpoints

### 1. **GET `/video-feed`**

Streams live video feed with gesture detection overlays.

**Response:** MJPEG video stream (multipart/x-mixed-replace)

**Usage:**

```html
<img src="http://localhost:5000/video-feed" />
```

---

### 2. **POST `/clear-all`**

Clears all accumulated tokens and resets the detection state.

**Request Body:**

```json
{}
```

**Response:**

```json
{
  "message": "All data cleared",
  "status": "success"
}
```

---

### 3. **POST `/stop-stream`**

Stops the video stream and releases webcam resource.

**Request Body:**

```json
{}
```

**Response:**

```json
{
  "message": "Stream stopped",
  "status": "success"
}
```

---

### 4. **GET `/get-text`**

Retrieves the current recognized text.

**Response:**

```json
{
  "text": "Hello friend"
}
```

---

### 5. **GET `/status`**

Gets the current system status and state information.

**Response:**

```json
{
  "camera_status": "active",
  "current_tokens": ["hello", "friend"],
  "final_sentence": "Hello, friend.",
  "last_gesture": "friend"
}
```

---

## 🛠️ Development Guide

### Running Tests

```bash
# Frontend tests
cd frontend
npm test

# Backend tests (if available)
cd backend
python -m pytest
```

### Building for Production

#### Frontend Build

```bash
cd frontend
npm run build
```

This creates an optimized production build in the `frontend/build/` directory.

#### Backend Deployment

For production deployment, use a production WSGI server:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 server.py
```

### Code Organization Best Practices

- **Backend:** Keep gesture detection logic in `detect_core.py`, API routes in `server.py`
- **Frontend:** Maintain component isolation in separate files, styles in dedicated CSS files
- **Models:** Store trained models in `backend/models/` directory
- **Data:** Keep datasets in `backend/dataset/` directory

---

## 🤝 Contributing

We welcome contributions! To contribute:

1. **Fork the repository**
2. **Create a feature branch:**
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes** with descriptive commits
4. **Push to your fork:**
   ```bash
   git push origin feature/your-feature-name
   ```
5. **Create a Pull Request** with detailed description

### Areas for Contribution

- Additional gesture recognition classes
- Improved grammar correction rules
- Performance optimizations
- UI/UX enhancements
- Documentation improvements
- Bug fixes and error handling

---

## 📝 License

This project is open-source and available under the **MIT License**. Feel free to use, modify, and distribute as per license terms.

---

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'mediapipe'"

**Solution:** Ensure you're using Python 3.8-3.11 and have installed requirements correctly:

```bash
pip install -r requirements.txt --no-cache-dir
```

### Issue: Webcam not detected

**Solution:**

- Check system permissions for camera access
- Ensure no other application is using the webcam
- Try reconnecting the USB camera

### Issue: Backend server won't start

**Solution:**

- Check if port 5000 is already in use
- Verify Python version: `python --version`
- Check Flask installation: `pip install flask flask-cors`

### Issue: Frontend won't connect to backend

**Solution:**

- Verify backend is running on `http://localhost:5000`
- Check browser console for CORS errors
- Ensure Flask-CORS is installed on backend

### Issue: Low gesture recognition accuracy

**Solution:**

- Ensure proper lighting conditions
- Position hand clearly in frame
- Hold gesture steady for at least 7 frames
- Retrain model with more diverse samples

---

## 📚 Additional Resources

- **MediaPipe Documentation:** https://developers.google.com/mediapipe
- **OpenCV Tutorials:** https://docs.opencv.org/
- **React Documentation:** https://react.dev/
- **Flask Documentation:** https://flask.palletsprojects.com/
- **scikit-learn Guide:** https://scikit-learn.org/

---

## 👥 Team & Credits

**Project:** SignifyAI - Gesture Recognition & Translation System  
**Purpose:** 5th Semester AI Project  
**Created:** January 2026

---

## 📧 Support & Feedback

Have questions or suggestions? Feel free to:

- Create an issue in the repository
- Submit a feature request
- Contribute improvements via pull request

**Happy Gesture Recognition! 🎉**

---

**Last Updated:** January 23, 2026  
**Status:** Active Development
