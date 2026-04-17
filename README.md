# 🙏 AI Guru Ji - Your Personal Vedic Mentor

Welcome to the **AI Guru Ji** application! This is a comprehensive, personalized Vedic assistant that combines Astrology, Health Tracking, and Voice Interaction to guide you in your daily life.

## 🌟 Features

- **Personalized Astrology:** Guru Ji analyzes your birth chart (Kundli) to provide guidance based on your planetary positions.
- **Health Data Sync:** Simulated integration with health metrics (steps, sleep, heart rate) to provide lifestyle advice.
- **Voice Integration:** Guru Ji speaks to you! Responses are converted to speech using high-quality AI voices.
- **Proactive Advice:** Guru Ji monitors your activity and context to provide timely, wise reminders.
- **Bilingual Support:** Guru Ji speaks in a mix of Hindi and English for a natural, traditional feel.

## 🚀 Setup Instructions

### 1. Prerequisites
- Python 3.8 or higher
- An OpenAI API Key (for the AI engine and Voice)
- (Optional) AstrologyAPI.com credentials for real-time birth chart data

### 2. Installation
Extract the ZIP file and navigate to the project directory:
```bash
cd guru_ji_app
```

Create and activate a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

Install the required dependencies:
```bash
pip install -r requirements.txt
```

### 3. Configuration
Set your OpenAI API Key as an environment variable:
```bash
export OPENAI_API_KEY="your_openai_api_key_here"
# On Windows: set OPENAI_API_KEY=your_openai_api_key_here
```

### 4. Running the Application
Start the Flask server:
```bash
python src/main.py
```

Open your web browser and go to:
[http://127.0.0.1:5000](http://127.0.0.1:5000)

## 📱 How to Use

1. **Profile Setup:** Go to the "Profile" section and enter your birth details. This allows Guru Ji to calculate your birth chart.
2. **Chat:** Start talking to Guru Ji about your life, health, or career.
3. **Voice:** Toggle the "Voice" button to hear Guru Ji's responses.
4. **Health:** Check the health dashboard on the right to see your simulated activity and Guru Ji's health-related advice.

---
*May your journey be guided by wisdom and peace.* 🙏
