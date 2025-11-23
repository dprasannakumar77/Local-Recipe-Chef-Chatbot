#  Local LLM Recipe Chatbot 🤖🍳
**AI-powered recipe generator that runs entirely on your local machine
egg, onion, tomato → Egg Bhurji Recipe | chicken, rice → Chicken Rice Bowl | potato, spices → Crispy Potato Snacks**


## 📑 Table of Contents
1.[🎯 Why This Project?](#why-this-project)

2.[✨ Features](#features)

3.[🚀 Quick Start](#Quick-Start)

4.[📁 Project Structure](#Project-Structure)

5.[⚙️ Setup & Installation](#Setup-Installation)

6.[▶️ How to Run](#how-to-run)  

7.[📊 Sample Inputs & Outputs](#Sample-Inputs-Outputs)

8.[🔧 Customization](#customization)

9.[❓ Troubleshooting](#troubleshooting)

10.[📄 License](#license)

---
# 1. 🎯 Why This Project? <a name="why-this-project"></a>

Traditional recipe apps require internet and cloud APIs. This tool generates recipes locally — ideal for:

✅ Privacy-focused cooking - No data sent to cloud servers

✅ Offline usage - Works completely without internet

✅ Instant recipes - Get cooking ideas from available ingredients

✅ Learning AI - Understand local LLM deployment

✅ Customizable - Easy to fine-tune with personal recipes

---
# 2. ✨ Features <a name="features"></a>
| Feature | Description |
|---------|-------------|
| 🤖 Local AI Processing | Runs TinyLlama 1.1B entirely on your machine |
| ⚡ Lightning Fast | 3-6 seconds response time per recipe |
| 🌐 Beautiful Web UI | Streamlit-based chat interface |
| 🔌 REST API | FastAPI backend for integration |
| 📱 Mobile Friendly | Responsive design works on all devices |
| 🔒 100% Private | No data leaves your computer |
| 🎯 Easy Setup | Simple installation, no complex configuration |

---
# 3. 🚀 Quick Start <a name="Quick-Start"></a>

### Install all dependencies in one command
pip install fastapi streamlit transformers torch uvicorn requests

### Terminal 1 - Start AI backend
uvicorn app:app --reload --port 8000

### Terminal 2 - Start web interface  
streamlit run chatbot_ui.py

---
# 4. 📁 Project Structure <a name="Project-Structure"></a>
recipe-chatbot/

│

├── 🤖 app.py                 # FastAPI backend with AI model

├── 🌐 chatbot_ui.py          # Streamlit web interface

├── 📋 requirements.txt       # Python dependencies

├── 🎯 fine_tune.py           # Model training script (optional)

├── 📊 recipes_dataset.json   # Training data (optional)

└── 📖 README.md             # This file

---
# 5. ⚙️ Setup & Installation <a name="Setup-Installation"></a>
### Prerequisites

Python 3.8 or higher

4GB RAM (8GB recommended)

2GB free disk space

### Installation Steps
### Create project directory
mkdir recipe-chatbot && cd recipe-chatbot

### Install dependencies
pip install fastapi==0.104.0 streamlit==1.28.0 transformers==4.35.0 torch==2.1.0 uvicorn==0.24.0 requests==2.31.0

### Verify installation
python -c "import fastapi, streamlit, transformers; print('✅ All packages installed successfully!')"

---
# 6. ▶️ How to Run <a name="how-to-run"></a>
### Option 1: Basic Recipe Generator
### Terminal 1 - Start backend
uvicorn app:app --reload --port 8000

### Terminal 2 - Start frontend
streamlit run chatbot_ui.py

### Expected Output
🚀 Loading AI model... (30 seconds first time)

✅ Model loaded successfully!

📡 Application startup complete

🌐 Server running on http://localhost:8000

---
# 7. 📊 Sample Inputs & Outputs <a name="Sample-Inputs-Outputs"></a>
| Input | Best Match | Response Time |
|-------|------------|---------------|
| egg, onion, tomato | Egg Bhurji Recipe | 3.2s |
| chicken, rice, vegetables | Chicken Rice Bowl | 4.1s |
| potato, spices | Crispy Potato Snacks | 3.8s |
| pasta, tomato, cheese | Pasta Dish | 3.5s |
| flour, sugar, eggs | Simple Cake Recipe | 3.9s |

---
# 8. 🔧 Customization <a name="customization"></a>
| Want to... | How to do it |
|------------|--------------|
| Use different LLM | Change `model_name` in `app.py` |
| Make responses faster | Reduce `max_new_tokens=150` |
| Get more creative recipes | Increase `temperature=0.9` |
| Add more recipe styles | Fine-tune with `fine_tune.py` |
| Change response format | Modify the prompt template |

### Performance Optimization
### For low-RAM systems (4GB)
model_name = "microsoft/DialoGPT-small"

max_new_tokens = 150

### For high-quality recipes (8GB+ RAM)
model_name = "Qwen/Qwen2-1.5B-Instruct"

max_new_tokens = 350
# Fine-tuning Example
### Add to recipes_dataset.json
[
  {
    "ingredients": "egg, onion, tomato",

    "recipe": "Egg Bhurji: 1. Chop onions... 2. Heat oil... [your style]"
  }
]

Run fine-tuning

python fine_tune.py

---
# 9. ❓ Troubleshooting <a name="troubleshooting"></a>
| Issue | Solution |
|-------|----------|
| ❌ Port 8000 already in use | Use `uvicorn app:app --port 8001` |
| 🚫 Model download fails | Check internet, wait 5 mins, restart |
| 💾 Out of memory | Use smaller model: `microsoft/DialoGPT-small` |
| 🔌 Connection refused | Ensure backend is running on port 8000 |
| 📦 Module not found | Run `pip install -r requirements.txt` |
| ⏳ Slow responses | Reduce `max_new_tokens=150` in `app.py` |


---
### Performance Tips
* First run: Model download takes 2-5 minutes

* Subsequent runs: Loads in 20-30 seconds

* Low RAM: Use CPU-only mode automatically

* Better quality: Upgrade to 1.5B parameter models

---
# 10. 📄 License <a name="license"></a>
* MIT License – Free for personal, academic, and commercial use.
## Built With
🤗 Transformers - State-of-the-art NLP

🦙 TinyLlama - Efficient language model

⚡ FastAPI - High-performance API framework

🎈 Streamlit - Rapid web app development

---


<div align="center">
⭐ Star this repo if you found it helpful!

Built with ❤️ using Open Source AI

🍳 Happy Cooking with AI! 🥘
