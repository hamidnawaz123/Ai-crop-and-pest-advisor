# 🌿 AgriSense AI — Crop & Pest Advisor
### SMIT Peshawar Hackathon 2025

> AI-powered crop diagnosis using **Gemini Vision + RAG (ChromaDB) + Live Weather**

---

## 🚀 Setup (5 minutes)

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Add your API key
```bash
# Copy the example file
cp .env.example .env

# Edit .env and paste your Gemini API key
# Get free key at: https://aistudio.google.com/app/apikey
```

### 3. Build the knowledge base (run ONCE)
```bash
python ingest.py
```
Expected output: `✅ Ingested 35 knowledge chunks into ChromaDB.`

### 4. Start the server
```bash
uvicorn main:app --reload
```

### 5. Open in browser
```
http://localhost:8000
```

---

## 📁 Project Structure

```
crop_advisor/
├── knowledge_base.py   # Built-in agriculture knowledge (35+ entries)
├── ingest.py           # Seeds ChromaDB — run once
├── pipeline.py         # Vision + RAG + Weather pipeline
├── main.py             # FastAPI server
├── static/
│   └── index.html      # Professional frontend UI
├── .env                # Your API key (not committed)
├── .env.example        # Template
└── requirements.txt
```

---

## 🔧 Tech Stack

| Component | Technology |
|-----------|-----------|
| LLM + Vision | Google Gemini 1.5 Flash |
| Vector DB | ChromaDB (local) |
| Embeddings | `all-MiniLM-L6-v2` (sentence-transformers) |
| Weather API | Open-Meteo (free, no key needed) |
| Backend | FastAPI + Uvicorn |
| Frontend | Vanilla HTML/CSS/JS |

---

## 💡 How It Works

1. **Farmer uploads photo** → Gemini Vision analyses visible symptoms
2. **RAG Pipeline** → ChromaDB retrieves top-4 relevant knowledge chunks
3. **Weather** → Open-Meteo fetches live conditions for farmer's location
4. **Diagnosis** → Gemini generates grounded advice using retrieved context only
5. **Sources shown** → Every recommendation traced to a knowledge source

---

## 🌾 Covered Crops & Problems

- **Wheat**: Leaf rust, yellow rust, loose smut, powdery mildew, aphids
- **Rice**: Blast, bacterial blight, sheath blight, stem borer
- **Cotton**: Leaf curl virus, bollworm, whitefly, mealybug
- **Maize**: Grey leaf spot, fall armyworm, stem borer
- **Tomato**: Early blight, late blight, fusarium wilt, fruit borer
- **Potato**: Late blight
- **Mango**: Anthracnose, hopper, powdery mildew
- **Soil**: N/P/K deficiency, iron, zinc, salinity, waterlogging
- **General**: IPM, drought stress, overwatering

---

*Built for SMIT Peshawar AI Hackathon 2025*
