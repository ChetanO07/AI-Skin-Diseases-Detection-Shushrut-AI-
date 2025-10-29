# शुश्रुत (Shushrut AI) - Dermatology Diagnostic System 🏥

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.120.1-green.svg)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.50.0-red.svg)](https://streamlit.io/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.9.0-orange.svg)](https://pytorch.org/)

An advanced computer-aided diagnostic platform for skin disease classification using deep learning and AI-powered analysis.

## 🌟 Features

- **Multi-Model Ensemble Analysis**: Combines CNN and DenseNet architectures for accurate predictions
- **AI-Powered Diagnostics**: Integrates Google Gemini for comprehensive medical reports
- **Real-Time Image Processing**: Supports upload, camera capture, and dermatoscope input
- **Professional Medical UI**: Clean, modern interface designed for healthcare professionals
- **9 Disease Classifications**:
  - Actinic Keratosis
  - Atopic Dermatitis
  - Benign Keratosis
  - Dermatofibroma
  - Melanocytic Nevus
  - Melanoma
  - Squamous Cell Carcinoma
  - Tinea Ringworm Candidiasis
  - Vascular Lesion

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────┐
│                  Frontend (Streamlit)               │
│         Professional Medical UI - Port 8502         │
└─────────────────┬───────────────────────────────────┘
                  │
                  │ HTTP Requests
                  ▼
┌─────────────────────────────────────────────────────┐
│             Backend (FastAPI + Uvicorn)             │
│              REST API - Port 8000                   │
├─────────────────────────────────────────────────────┤
│  ┌──────────────┐  ┌──────────────┐                │
│  │  PyTorch CNN │  │  PyTorch     │                │
│  │  Model       │  │  DenseNet    │                │
│  └──────────────┘  └──────────────┘                │
│           │               │                         │
│           └───────┬───────┘                         │
│                   ▼                                 │
│         ┌─────────────────┐                         │
│         │  Gemini AI      │                         │
│         │  Report Gen     │                         │
│         └─────────────────┘                         │
└─────────────────────────────────────────────────────┘
```

## 🚀 Installation

### Prerequisites
- Python 3.12 or higher
- pip package manager
- Git

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/shushrut-ai.git
cd shushrut-ai
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Set Up Environment Variables
Create a `.env` file in the root directory:
```env
GOOGLE_API_KEY=your_google_gemini_api_key_here
GROQ_API_KEY=your_groq_api_key_here
```

### Step 4: Download Model Files
Place your trained PyTorch model files in:
- `models/skin_disease_model.pth`
- `DL_models_train_test/src/models/`

## 🎮 Usage

### Start the Backend Server
Open a terminal and run:
```bash
python main.py
```
Backend will start on: `http://127.0.0.1:8000`

### Start the Frontend Application
Open another terminal and run:
```bash
streamlit run app.py
```
Frontend will start on: `http://localhost:8502`

### Access the Application
Open your browser and navigate to: **http://localhost:8502**

## 📊 Project Structure

```
Skin_Cancer/
├── app.py                      # Streamlit frontend application
├── main.py                     # FastAPI backend server
├── predict_c.py                # CNN model prediction
├── predict_d.py                # DenseNet model prediction
├── cap.py                      # Camera capture utility
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables (not in repo)
├── .gitignore                 # Git ignore rules
├── models/                     # Trained model files
│   ├── skin_disease_model.pth
│   └── model_epoch_25.pth
├── notebooks/                  # Development notebooks
│   ├── model.py
│   ├── train.py
│   └── test.py
├── src/                        # Source code
└── DL_models_train_test/      # Model training scripts
```

## 🔬 Models

### Primary CNN Model
- Architecture: Custom Convolutional Neural Network
- Input: 128x128 RGB images
- Output: 9-class disease classification
- Location: `models/skin_disease_model.pth`

### Secondary DenseNet Model
- Architecture: DenseNet with custom classifier
- Hybrid approach combining CNN and transfer learning
- Enhanced feature extraction

## 🛡️ Disclaimer

**For Professional Medical Use Only**

This is an AI-assisted diagnostic tool designed to support healthcare professionals. It should NOT be used as a primary diagnostic tool. Always consult a qualified dermatologist for confirmed diagnosis and treatment.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Authors

- Your Name - Chetan Dugar

## 🙏 Acknowledgments

- PyTorch team for the deep learning framework
- Streamlit for the amazing UI framework
- Google for the Gemini AI API
- Medical professionals who provided domain expertise

## 📧 Contact

For questions or support, please contact: chetandugar007@gmail.com

---

**© 2025 Shushrut AI Technologies. All Rights Reserved.**

*Built with ❤️ for better healthcare*
