# AI-Powered Lead Generation System

> **An intelligent, end-to-end pipeline that discovers local businesses, analyzes their digital footprint, and uses LLMs to generate qualified sales leads with personalized pitches.**

---

## 🎯 Project Overview

This project demonstrates a **full-stack AI engineering workflow** that automates B2B lead generation for digital agencies. It combines **real-world API integration**, **web intelligence gathering**, **LLM-powered reasoning**, and **interactive data visualization** into a production-ready Streamlit application.

**Built to showcase:** API orchestration, prompt engineering, data pipeline design, and modern Python architecture.

---

## 🏗️ System Architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐     ┌──────────────────┐
│  Google Places  │────▶│  Website         │────▶│  LLM Scorer     │────▶│  SQLite +        │
│  API (New)      │     │  Analyzer        │     │  (GPT-4o-mini)  │     │  Streamlit UI    │
└─────────────────┘     └──────────────────┘     └─────────────────┘     └──────────────────┘
        │                        │                        │                        │
        ▼                        ▼                        ▼                        ▼
• Business discovery       • PageSpeed Insights     • Service categorization   • Interactive filtering
• Location-based search    • Chat/Booking/E-comm    • Lead scoring (1-100)     • Status tracking
• Rich metadata            • Mobile performance     • Personalized pitches     • CSV export
```

---

## ✨ Key Features

| Module | Technology | Innovation |
|--------|------------|------------|
| **Business Discovery** | Google Places API (New) | Text-based search with rich field masking for efficiency |
| **Web Intelligence** | PageSpeed Insights API + BeautifulSoup | Dual analysis: performance metrics + semantic feature detection |
| **AI Reasoning** | OpenAI GPT-4o-mini (JSON mode) | Structured output with prompt-engineered service taxonomy |
| **Data Persistence** | SQLAlchemy + SQLite | Normalized schema with deduplication via `place_id` |
| **Human-in-the-Loop** | Streamlit `data_editor` | Editable status column with real-time DB sync |
| **Export** | Pandas CSV | One-click lead export for CRM integration |

---

## 🧠 AI-Driven Lead Scoring Logic

The LLM evaluates each business against a **4-category service taxonomy**:

| Service Tag | Trigger Conditions | Typical Pitch |
|-------------|-------------------|---------------|
| **Full-Stack Website** | No website / severely outdated / missing booking & e-comm | "You have 120+ reviews but no website — we'll build a conversion-focused site with online booking." |
| **Frontend / Redesign** | Site exists but slow (<50 Lighthouse) / not mobile-friendly | "Your mobile PageSpeed is 32/100 — we'll rebuild a fast, responsive frontend that converts visitors." |
| **AI Chatbot** | High review volume + customer interaction but no chat widget | "With 200+ reviews, you're losing leads after hours — our AI chatbot captures inquiries 24/7." |
| **AI Agent** | Good traffic + manual booking/FAQ processes | "Automate 80% of booking calls with an AI agent that integrates with your calendar." |

**Scoring factors:** Review count, star rating, website presence, performance score, missing features, category fit.

---

## 🛠️ Tech Stack

```
Backend:        Python 3.10+, SQLAlchemy 2.0, SQLite
APIs:           Google Places (New), PageSpeed Insights, OpenAI
Web Scraping:   requests, BeautifulSoup4
Data:           pandas, python-dotenv
Frontend:       Streamlit (interactive data grid, real-time filtering)
LLM:            OpenAI GPT-4o-mini (structured JSON output)
```

---

## 📦 Installation & Setup

```bash
# Clone repository
git clone https://github.com/Moeed-codes/Lead_Generater_Tool.git
cd Lead_Generater_Tool

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment variables
cp .env.example .env  # Create this file with your keys
```

**Required API Keys (`.env`):**
```env
GOOGLE_PLACES_API_KEY=your_places_key
GOOGLE_PAGESPEED_API_KEY=your_pagespeed_key
OPENAI_API_KEY=your_openai_key
```

```bash
# Run the application
streamlit run app.py
```

---

## 📊 Sample Workflow

1. **Search** → Enter `"dentists in Austin TX"` or `"roofers in Miami FL"`
2. **Discover** → Fetches 20+ businesses with ratings, reviews, websites
3. **Analyze** → Runs PageSpeed + content scan on each website
4. **Score** → LLM categorizes, scores (1-100), writes personalized pitch
5. **Filter** → Interactive UI: filter by service tag, status, minimum score
6. **Act** → Update status (Contacted/Replied), export to CSV for CRM

---

## 🎓 Academic & Technical Highlights

### For MSc Admissions Committee

| Competency | Demonstrated By |
|------------|-----------------|
| **System Design** | Modular pipeline with clear separation of concerns (API, Analysis, LLM, Storage, UI) |
| **API Engineering** | Proper error handling, field masking for cost efficiency, rate-limit awareness |
| **Prompt Engineering** | Structured JSON output, few-shot taxonomy, constrained classification |
| **Data Engineering** | Deduplication strategy, normalized schema, incremental processing |
| **Human-AI Collaboration** | Editable grid with DB sync — human validates AI decisions |
| **Production Readiness** | Environment config, graceful degradation (missing keys/APIs), export capability |

### Potential Research Extensions

- **Multi-agent orchestration** (LangGraph): Separate agents for discovery, analysis, scoring, outreach
- **Embedding-based similarity**: Cluster leads by website tech stack or service offering
- **Active learning**: Retrain scorer on human feedback (status changes → Replied)
- **A/B testing framework**: Compare pitch variants, track conversion rates
- **GraphRAG**: Enrich leads with competitor analysis, local market data

---

## 📁 Project Structure

```
Lead_Generater_Tool/
├── app.py                 # Streamlit UI + orchestration pipeline
├── database.py            # SQLAlchemy models + session management
├── google_places.py       # Google Places API (New) client
├── website_analyzer.py    # PageSpeed + BeautifulSoup analysis
├── llm_scorer.py          # OpenAI structured prompting
├── requirements.txt       # Pinned dependencies
├── .env                   # API keys (gitignored)
└── leads.db               # SQLite database (gitignored)
```

---

## 🚀 Future Roadmap

- [ ] **Async pipeline** with `asyncio`/`aiohttp` for parallel website analysis
- [ ] **Vector DB** (Chroma/Pinecone) for semantic lead search
- [ ] **Email/LinkedIn outreach automation** with personalized sequences
- [ ] **Dashboard analytics**: conversion funnel, service tag distribution, ROI tracking
- [ ] **Docker + CI/CD** for cloud deployment
- [ ] **Fine-tuned scorer** on historical outreach outcomes

---

## 📄 License

MIT License — Free for academic and commercial use.

---

## 👨‍💻 Author

**Moeed** — MSc Computer Science Applicant  
[GitHub](https://github.com/Moeed-codes) • [LinkedIn](https://linkedin.com/in/your-profile)

> *This project was built to demonstrate end-to-end AI engineering capability — from raw API data to actionable business intelligence. Open to research collaborations and industry opportunities.*