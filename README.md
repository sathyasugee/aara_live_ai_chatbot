# aara_live_ai_chatbot
# AARA - Binghalib AI Assistant 💬

An intelligent chatbot powered by AI for Binghalib Group, providing information about Manufacturing, Engineering, Trading, Services, and Careers.

## 🌟 Features

- **Beautiful UI** - Gradient design with Binghalib website background
- **Streaming Responses** - Real-time character-by-character output
- **Multi-Division Support** - Handles Manufacturing, Engineering, Trading, Services queries
- **Vector Search** - Fast semantic search using FAISS
- **Intelligent Routing** - AI-powered query classification

## 🚀 Quick Start

### 1. Install Dependencies

```bash
# Activate your virtual environment
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows

# Install required packages
pip install sentence-transformers
pip install streamlit
pip install langchain-groq
pip install langchain
pip install langchain-community
pip install python-dotenv
pip install faiss-cpu
```

### 2. Configure Environment

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your Groq API key from: https://console.groq.com/

### 3. Update Groq Model (IMPORTANT)

The model `llama3-8b-8192` has been decommissioned. Update all agent files to use:

```python
# In all agent files (manufacturing_agent.py, engineering_agent.py, etc.)
# Change from:
ChatGroq(model="llama3-8b-8192", ...)

# To:
ChatGroq(model="llama-3.1-8b-instant", ...)
```

**Files to update:**
- `core/orchestrator.py` ✅ (Already updated in the new file)
- `agents/manufacturing_agent.py`
- `agents/engineering_agent.py`
- `agents/trading_agent.py`
- `agents/services_agent.py`

### 4. Run the Application

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

## 📁 Project Structure

```
aara_live_ai_chatbot/
├── app.py                      # Main Streamlit application
├── core/
│   └── orchestrator.py         # Query routing logic
├── agents/
│   ├── manufacturing_agent.py
│   ├── engineering_agent.py
│   ├── trading_agent.py
│   └── services_agent.py
├── ingestion/
│   └── embedder.py            # Text embedding
├── vector_store/
│   └── faiss_store.py         # Vector database
├── config/
│   ├── engineering.yaml
│   ├── manufacturing.yaml
│   └── prompts.yaml
└── .env                       # Environment variables
```

## 🔧 Model Update Instructions

### Current Supported Groq Models (Feb 2026)

Replace `llama3-8b-8192` with one of these:

| Model | Use Case |
|-------|----------|
| `llama-3.1-8b-instant` | Fast responses (Recommended) |
| `llama-3.3-70b-versatile` | More powerful, slower |
| `mixtral-8x7b-32768` | Alternative option |

### How to Update

1. **Find and Replace** in all agent files:
```python
# Search for:
ChatGroq(model="llama3-8b-8192"

# Replace with:
ChatGroq(model="llama-3.1-8b-instant"
```

2. **Example Fix** (manufacturing_agent.py):
```python
from langchain_groq import ChatGroq

class ManufacturingAgent:
    def __init__(self, vectorstore, embedder):
        self.llm = ChatGroq(
            model="llama-3.1-8b-instant",  # Updated model
            temperature=0.3,
            max_tokens=500
        )
        # ... rest of code
```

## 🎨 UI Customization

The new app includes:
- ✅ Binghalib website background (semi-transparent)
- ✅ Streaming text output with typing effect
- ✅ Gradient purple theme
- ✅ Smooth animations
- ✅ Mobile-responsive design
- ✅ Clean, modern interface

## 📊 Key Improvements

### Streaming Output
```python
def stream_response(text, delay=0.02):
    """Simulate streaming by yielding characters"""
    import time
    for char in text:
        yield char
        time.sleep(delay)
```

### Background Website
```html
<iframe class="background-website" 
        src="https://www.binghalib.com/" 
        frameborder="0">
</iframe>
```

### Cached Components
```python
@st.cache_resource
def initialize_components():
    # Components are initialized once and cached
    return orchestrator, embedder, vectorstore
```

## 🐛 Troubleshooting

### Error: `sentence-tranformers` not found
**Solution:** Correct spelling is `sentence-transformers`
```bash
pip install sentence-transformers
```

### Error: Model decommissioned
**Solution:** Update model to `llama-3.1-8b-instant` in all agent files

### Background website not loading
**Solution:** Check internet connection and iframe support in browser

### Streaming too fast/slow
**Solution:** Adjust `delay` parameter in `stream_response()` function

## 📞 Support

For issues or questions:
- Email: info@binghalib.com
- Phone: +971-6-513-5777
- Website: https://www.binghalib.com

## 📄 License

© 2024 Binghalib Group. All rights reserved.