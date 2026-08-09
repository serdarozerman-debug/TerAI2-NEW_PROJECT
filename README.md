# TerAI2: AI Psychology Simulator

**Clinical Skills Observation Platform for Psychology Students**

🧠 A Turkish-language AI Psychology Simulator where students role-play as clients conversing with an AI therapist, while every therapist intervention is live-labeled with its micro-skill and therapeutic approach (ekol).

## 📋 Project Overview

TerAI2 addresses a critical gap in psychology education: observational learning of clinical skills. Unlike literature-dominant paradigms (student-as-therapist), TerAI2 uses **student-as-client, AI-as-therapist** for **gözlemsel öğrenme** (observational learning).

**Core Innovation:** Real-time labeling of therapeutic interventions with micro-skill taxonomy + ekol kernel + session FSM, grounded in:
- Observational learning theory (Bandura)
- Video-modeling evidence (Turkish study, N=41, CASES improvement)
- Deliberate practice framework (Rousmaniere)
- Therapeutic competency research (Ivey, Hill, Bordin)

## 🚀 Quick Start (Phase 1)

### Prerequisites
- **Node.js** 20+ (frontend)
- **Python** 3.11+ (backend)
- **Docker** & **Docker Compose** (PostgreSQL, Redis)

### Frontend
```bash
cd frontend
npm install
npm run dev  # http://localhost:3000
```

### Backend
```bash
cd backend
pip install -r requirements.txt
python app/main.py  # http://localhost:8000
```

### Database
```bash
docker-compose up -d
```

## ✅ Phase 1 Deliverables (Weeks 1-2)

- [x] Project structure (frontend + backend)
- [x] Next.js 14 foundation with Tailwind CSS
- [x] Redux store (user, session, analysis)
- [x] Home page with TerAI2 branding
- [x] FastAPI backend scaffold
- [x] Docker Compose (PostgreSQL, Redis)
- [x] Environment configuration

⏳ **Next:** Auth pages, dashboard, session UI, database schema

## 🎯 Tech Stack

| Layer | Technology | Details |
|-------|-----------|----------|
| **Frontend** | Next.js 14, React 18, TypeScript, Tailwind, Redux | SSR, file-based routing, type-safe |
| **Backend** | FastAPI, Python 3.11+, Pydantic | Async-first, OpenAPI docs |
| **Database** | PostgreSQL 15+, SQLAlchemy | ACID, async drivers |
| **Cache** | Redis 7 | Session state, Celery broker |
| **LLM** | OpenAI GPT-4 (+ local Llama fallback) | Deterministic skeleton + natural language |
| **ASR** | Whisper (local) | No API latency, privacy-preserving |
| **TTS** | ElevenLabs (+ Azure fallback) | Natural voice, streaming |
| **Avatar** | HeyGen or Simli | Pre-made, lip-sync capable |

## 📚 Project Documentation

Full technical documentation:
- `/docs/` — 10+ markdown files covering architecture, API, deployment
- Implementation Plan (a0c5780d-...) — 8-phase roadmap (28 weeks)
- Source Documents — 9 Turkish-language research documents

## 🔐 Compliance

✅ **EU AI Act + KVKK:**
- Behavioral metrics only (no biometric emotion detection)
- 30-day audio retention + encryption
- User consent + data export/deletion

## 🧪 Research Foundation

**Pilot Study (Phase 8, N=60):**
- Primary: CASES (Counseling Self-Efficacy)
- Expected: 20–30% improvement (Turkish video-modeling baseline)
- Design: 2×2 (Labels × Feedback)

---

**Built with:** Next.js 14 · FastAPI · PostgreSQL · Redis · React 18  
**For:** Psychology Students · Clinical Education · Observational Learning  
**Status:** Phase 1 Complete (Foundation) — Ready for Phase 2-8
