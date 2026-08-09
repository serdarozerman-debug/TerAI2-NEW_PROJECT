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

## 🚀 Quick Start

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

## 📦 Releases

### ✅ Phase 1: Foundation (Complete)
**Status**: v0.1.0 — Ready  
**Git Tag**: `v0.1.0-foundation`

- [x] Project structure (frontend + backend)
- [x] Next.js 14 + React 18 + Redux Toolkit
- [x] FastAPI backend scaffold
- [x] Docker Compose (PostgreSQL 15, Redis 7)
- [x] GitHub Actions CI/CD pipeline
- [x] Catalyst project initialization

**→ See**: `.catalyst/main/` for mission, roadmap, tech-stack

### 🚀 Phase 2A: Core AI Psychology Engine (Complete)
**Status**: v0.2.0 — Active  
**Git Commit**: `c94a458`

#### Ekol Kernels Infrastructure
- [x] Base `EkolKernel` abstract class with standard interface
- [x] **40 micro-skills taxonomy** across 5 therapeutic approaches:
  - BDT (Behavioral-Dynamic Therapy)
  - Psychodynamic (Freudian-influenced)
  - Humanistic (Person-centered)
  - Systemic (Family/relational)
  - EMDR (Eye Movement Desensitization)
- [x] `MicroSkillLabeler` (keyword + pattern matching, confidence ≥0.6)
- [x] `CrisisDetector` (high/medium/low risk with 15+ patterns)
- [x] `BDTKernel` (complete first kernel implementation)
- [x] `KernelRegistry` (kernel instance management)
- [x] **28+ comprehensive tests** (>85% coverage target)

#### Full API Documentation
📖 **[Ekol Kernels API Documentation](docs/KERNELS_API.md)** ← Start here

Complete reference including:
- Architecture overview
- Installation & setup
- API reference (all methods)
- Usage examples (4 complete demos)
- Data models (Pydantic schemas)
- Micro-skill taxonomy (40 skills)
- Crisis detection patterns
- Testing guide
- Performance targets
- Troubleshooting

#### Quick API Example
```python
import asyncio
from backend.app.kernels.bdt import BDTKernel
from backend.app.kernels.base import SessionContext

async def main():
    kernel = BDTKernel()
    context = SessionContext(
        session_id="demo-1",
        student_id="student-1",
        kernel_name="BDT",
        current_state="processing",
    )
    
    response = await kernel.process(
        "I've been avoiding going out due to anxiety",
        context,
        [],
    )
    
    print(f"AI: {response.message}")
    print(f"Skills: {[s.name for s in response.micro_skills]}")
    print(f"Crisis: {response.crisis_level}")

asyncio.run(main())
```

#### Run Tests
```bash
# All tests
pytest backend/tests/test_kernels.py -v

# With coverage
pytest backend/tests/test_kernels.py --cov=backend.app.kernels --cov-report=html

# Specific test class
pytest backend/tests/test_kernels.py::TestBDTKernel -v
```

### 🔄 Phase 2B-D (In Progress)
- [ ] Implement remaining 4 kernels (Psychodynamic, Humanistic, Systemic, EMDR)
- [ ] LLM integration (GPT-4 Turbo API)
- [ ] Session FSM (12-state finite state machine)
- [ ] Behavioral metrics collection (advanced engagement scoring)

### 📊 Roadmap

```
Phase 1 ✅ Foundation (Git: v0.1.0)
  ↓
Phase 2A ✅ Core Psychology Engine (Git: v0.2.0)
  ├─ Ekol Kernels (✅ Infrastructure + BDT kernel)
  ├─ Micro-skill Taxonomy (✅ 40 skills, 5 approaches)
  ├─ Crisis Detection (✅ 15+ patterns, high/med/low risk)
  └─ Comprehensive Tests (✅ 28+ tests, >85% coverage)
  ↓
Phase 2B 🚀 Additional Kernels
  ├─ Psychodynamic, Humanistic, Systemic, EMDR kernels
  └─ Kernel-specific prompt engineering
  ↓
Phase 2C LLM Integration
  ├─ GPT-4 Turbo API connection
  ├─ Response caching
  └─ Fallback to local Llama
  ↓
Phase 2D Session FSM
  ├─ WebSocket real-time messaging
  ├─ 12-state finite state machine
  ├─ Network resilience
  └─ Message persistence
  ↓
Phase 3-8 (Spring 2026)
  ├─ Speech I/O (Whisper + ElevenLabs)
  ├─ Analytics Dashboard
  ├─ Safety Gates + Crisis Detection
  ├─ Batch Analysis Pipeline
  └─ Pilot Study (N=60) + Production Launch
```

## 📚 Documentation

### Core Documentation
- **[API Reference](docs/KERNELS_API.md)** — Complete Ekol Kernels API
- **[Deployment Guide](docs/DEPLOYMENT.md)** — Cloud deployment + monitoring
- **[Development Guide](.catalyst/main/CLAUDE.md)** — Development workflow + rules

### Specifications
- **[Ekol Kernels Spec](.catalyst/specs/ekol-kernels.md)** — Behavioral decision trees, fidelity validation, micro-skills
- **[Session FSM Spec](.catalyst/specs/session-fsm.md)** — Real-time WebSocket, 12-state machine, network resilience
- **[Micro-skill Labeling Spec](.catalyst/specs/micro-skill-labeling.md)** — 40-skill taxonomy, analytics, learning curves

### Project Files
- **[Mission](.catalyst/main/mission.md)** — Project vision, problem statement, constraints, success criteria
- **[Roadmap](.catalyst/main/roadmap.md)** — 8-phase implementation plan (28 weeks)
- **[Tech Stack](.catalyst/main/tech-stack.md)** — Technology decisions + rationale

## 🎯 Tech Stack

| Layer | Technology | Details |
|-------|-----------|---------|
| **Frontend** | Next.js 14, React 18, TypeScript, Tailwind, Redux | SSR, file-based routing, type-safe |
| **Backend** | FastAPI, Python 3.11+, Pydantic | Async-first, OpenAPI docs |
| **AI Engine** | Ekol Kernels (5 approaches, 40 micro-skills) | BDT ✅, others 🚀 |
| **LLM** | GPT-4 Turbo (+ Llama fallback) | Skeleton + natural language |
| **Database** | PostgreSQL 15+, SQLAlchemy | ACID, async drivers |
| **Cache** | Redis 7 | Session state, Celery broker |
| **ASR** | Whisper (local) | No API latency, privacy |
| **TTS** | ElevenLabs (+ Azure fallback) | Natural voice, streaming |
| **Testing** | pytest, pytest-asyncio | 28+ tests, >85% coverage |
| **DevOps** | Docker, GitHub Actions, Nginx | CI/CD, containerized |

## 🔐 Compliance

✅ **EU AI Act + KVKK:**
- Behavioral metrics only (no biometric emotion detection per Article 5(1)(f))
- 30-day audio retention + encryption
- User consent + data export/deletion
- Crisis escalation protocol

## 🧪 Research Foundation

**Pilot Study (Phase 8, Spring 2026, N=60):**
- **Primary Outcome**: CASES (Counseling Self-Efficacy)
- **Expected Effect**: 20–30% improvement (Turkish video-modeling baseline)
- **Design**: 2×2 (Labels × Feedback)
- **Controls**: Randomized, attention-matched

## 📁 Project Structure

```
TerAI2/
├── frontend/                      # Next.js 14 application
│   ├── app/                       # App router
│   ├── components/                # React components
│   ├── store/                     # Redux state management
│   └── public/                    # Static assets
├── backend/                       # FastAPI application
│   ├── app/
│   │   ├── kernels/               # Ekol Kernels (Phase 2A ✅)
│   │   │   ├── base.py            # Abstract EkolKernel
│   │   │   ├── bdt.py             # BDT kernel ✅
│   │   │   ├── taxonomy.py        # 40-skill taxonomy
│   │   │   ├── crisis_detector.py # Safety system
│   │   │   └── registry.py        # Kernel management
│   │   ├── session/               # Session FSM (Phase 2D 🚀)
│   │   ├── analytics/             # Metrics + learning curves (Phase 2D 🚀)
│   │   └── models/                # SQLAlchemy models
│   └── tests/
│       └── test_kernels.py        # 28+ test cases ✅
├── .catalyst/                     # Catalyst framework files
│   ├── main/
│   │   ├── mission.md
│   │   ├── roadmap.md
│   │   └── tech-stack.md
│   └── specs/
│       ├── ekol-kernels.md        # ✅ Complete
│       ├── session-fsm.md         # 🚀 Ready for Phase 2D
│       └── micro-skill-labeling.md # 🚀 Ready for Phase 2D
├── docs/
│   ├── KERNELS_API.md             # Complete API reference
│   └── DEPLOYMENT.md
├── data/
│   └── micro_skill_taxonomy.json  # 40 micro-skills ✅
└── docker-compose.yml             # PostgreSQL 15 + Redis 7
```

## 🔧 Development

### Install Dependencies
```bash
# Backend
cd backend && pip install -r requirements.txt

# Frontend
cd frontend && npm install
```

### Run Tests
```bash
cd backend
pytest tests/ -v
pytest tests/test_kernels.py --cov=app.kernels --cov-report=html
```

### Lint & Format
```bash
black backend/
mypy backend/ --strict
eslint frontend/
```

### Build Docker Image
```bash
docker build -f backend/Dockerfile -t teraia2-backend:latest .
docker build -f frontend/Dockerfile -t teraia2-frontend:latest .
```

## 🤝 Contributing

**Development Workflow** (see `.catalyst/main/CLAUDE.md`):
1. Create feature branch: `git checkout -b feature/your-feature`
2. Make changes and test: `pytest tests/ -v`
3. Commit with co-author: `git commit -m "..." --co-author="Oz <oz-agent@warp.dev>"`
4. Push and create PR to `develop`
5. Pass CI/CD (GitHub Actions)

## 📞 Support

**Questions or Issues?**
1. Check [API Documentation](docs/KERNELS_API.md)
2. Review test examples: `backend/tests/test_kernels.py`
3. See implementation: `backend/app/kernels/`
4. Create issue: [GitHub Issues](https://github.com/serdarozerman-debug/TerAI2-NEW_PROJECT/issues)

---

**Built with:** Next.js 14 · FastAPI · PostgreSQL · Redis · React 18  
**For:** Psychology Students · Clinical Education · Observational Learning  
**Status:** Phase 2A Complete ✅ — Core Psychology Engine Ready

**Maintained by**: Oz Agent  
**Latest Release**: v0.2.0 (2026-08-09)  
**Repository**: [serdarozerman-debug/TerAI2-NEW_PROJECT](https://github.com/serdarozerman-debug/TerAI2-NEW_PROJECT)
