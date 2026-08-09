# TerAI2 Technology Stack

## Frontend (Student UI)
| Component | Technology | Version | Rationale |
|-----------|-----------|---------|-----------|
| **Framework** | Next.js | 14.2.35 | SSR + static export, routing, API routes |
| **UI Library** | React | 18.3.1 | Component-based, hooks |
| **State Mgmt** | Redux Toolkit | 1.9.7 | Predictable state for complex session tracking |
| **Styling** | Tailwind CSS | 3.4.1 | Utility-first, rapid prototyping |
| **Type Safety** | TypeScript | 5.3.3 | Catch bugs at compile time |
| **Real-time** | Socket.IO Client | 4.7.2 | WebSocket for live student-AI chat |
| **API Client** | Axios | 1.6.5 | Request interceptors for auth |
| **Forms** | React Hook Form | 7.48.0 | Performant, minimal re-renders |
| **Charts** | Recharts | 2.10.3 | Analytics dashboard visualization |
| **Testing** | Jest + RTL | 29.7 | Unit + component testing |

## Backend (API Server)
| Component | Technology | Version | Rationale |
|-----------|-----------|---------|-----------|
| **Framework** | FastAPI | 0.109.0 | Async, auto-docs, validation |
| **Server** | Uvicorn | 0.27.0 | Production ASGI server |
| **ORM** | SQLAlchemy | 2.0.23 | Async support, migrations |
| **DB Driver** | asyncpg | 0.29.0 | Fast async Postgres |
| **Validation** | Pydantic | 2.5.3 | Request/response validation |
| **Auth** | Python-jose | 3.3.0 | JWT token management |
| **Password Hash** | Passlib + Bcrypt | 1.7.4 | Secure password hashing |
| **Task Queue** | Celery | 5.3.4 | Async batch jobs, analysis |
| **Caching** | Redis | 5.0.1 | Session state, rate limiting |
| **Real-time** | Socket.IO Server | 5.10.0 | WebSocket session management |
| **LLM Client** | OpenAI SDK | 1.3.10 | GPT-4 Turbo API calls |
| **Speech** | OpenAI Whisper | 20231117 | Student speech-to-text |
| **TTS** | ElevenLabs | 0.2.27 | AI therapist voice synthesis |
| **Testing** | Pytest | 7.4.3 | Unit + integration tests |
| **Linting** | Flake8 + Black | 6.1.0 + 23.12.1 | Code quality |

## Data Layer
| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| **Primary DB** | PostgreSQL | 15 Alpine | User accounts, sessions, metrics |
| **Cache Layer** | Redis | 7 Alpine | Session state, rate limits, task queue |
| **Migrations** | Alembic | (via SQLAlchemy) | Schema versioning |
| **Backups** | pg_dump | Native | Automated PostgreSQL snapshots |

## Deployment & Infrastructure
| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| **Containerization** | Docker | Latest | Multi-stage builds |
| **Orchestration** | Docker Compose | 3.8 | Local dev + testing |
| **CI/CD** | GitHub Actions | (cloud) | Testing, builds, deployments |
| **Container Registry** | GitHub GHCR | (cloud) | Store frontend + backend images |
| **Reverse Proxy** | Nginx | 1.25-alpine | SSL/TLS, load balancing |
| **Monitoring** | Prometheus | Latest | Metrics collection |
| **Dashboards** | Grafana | Latest | Visualization + alerts |
| **Error Tracking** | Sentry | (optional) | Production error reporting |

## AI/ML Components
| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| **LLM** | GPT-4 Turbo | API | Therapist responses |
| **Fallback LLM** | Llama 2 (via Replicate) | 70B | On-premise alternative |
| **Speech Recognition** | OpenAI Whisper | 20231117 | Student speech → text |
| **Text-to-Speech** | ElevenLabs API | Latest | Turkish voice synthesis |
| **Behavioral Analysis** | Scikit-learn | (optional) | Micro-skill prediction |
| **Decision Trees** | Custom Ekol Kernels | (built) | Therapeutic behavior logic |

## Development Tools
| Tool | Purpose |
|------|---------|
| **Version Control** | Git + GitHub |
| **Package Mgmt** | npm (frontend), pip (backend) |
| **Task Runner** | npm scripts, Makefile |
| **Env Management** | .env + python-dotenv |
| **API Docs** | Swagger/OpenAPI (FastAPI auto) |
| **Code Formatting** | Black, Prettier |
| **Linting** | Flake8, ESLint |
| **Type Checking** | MyPy, TypeScript |

## Security & Compliance
| Layer | Technology | Purpose |
|-------|-----------|---------|
| **TLS/SSL** | Let's Encrypt + Certbot | HTTPS encryption |
| **Secrets Mgmt** | GitHub Secrets | API keys, database passwords |
| **CORS** | FastAPI CORS middleware | Cross-origin requests |
| **Rate Limiting** | Redis + FastAPI | DDoS protection |
| **Logging** | Python logging + JSON | Audit trail |
| **Secrets Scanning** | TruffleHog | Prevent credential leaks |
| **Vulnerability Scan** | Trivy | Container image scanning |

## Monitoring & Logging
| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Application Logs** | Python logging (JSON) | Structured logging |
| **Infrastructure Logs** | Docker logs | Container diagnostics |
| **Metrics** | Prometheus scrape | CPU, memory, requests |
| **Dashboards** | Grafana | Real-time visualization |
| **Alerts** | Grafana alerts | Team notifications |

## Decision Rationale

### Why FastAPI + async?
- Handles 1000+ concurrent WebSocket connections
- Async request handling for LLM API calls (no blocking)
- Auto-generated OpenAPI documentation
- Pydantic validation prevents bad data at API boundary

### Why Redis?
- Sub-millisecond latency for session state
- Pub/Sub for real-time event broadcasting
- Task queue (Celery) for post-session analysis
- Native support for sorted sets (leaderboards, timing data)

### Why PostgreSQL?
- ACID compliance for financial/research data
- Full-text search for session transcripts
- JSON columns for flexible behavioral metrics
- Asynchronous support (asyncpg) avoids I/O blocking

### Why GPT-4 Turbo?
- Best-in-class understanding of therapeutic context
- Reasoning capability for fidelity checking
- Affordable pricing at scale ($0.01/1K input tokens)
- Fallback: Llama 2 for privacy-sensitive scenarios

### Why Whisper + ElevenLabs?
- Whisper: Accurate multilingual speech recognition, can run locally
- ElevenLabs: Natural Turkish voice (better than Google/Azure TTS)
- Both support offline mode for data privacy

### Why Socket.IO?
- Graceful fallback (WebSocket → polling)
- Built-in reconnection logic
- Works with Nginx reverse proxy
- Battle-tested at scale

## Performance Targets
- **API Response**: <200ms p95
- **WebSocket latency**: <100ms round-trip
- **TTS generation**: <2s per sentence
- **Session startup**: <3s end-to-end
- **Concurrent sessions**: 1000+ without degradation
- **Database queries**: <50ms p95

## Scaling Strategy
1. **Phase 1-2**: Monolithic on single server (PostgreSQL 15 + Redis)
2. **Phase 5+**: Separate API + background worker nodes
3. **Phase 7+**: Kubernetes (EKS/GKE) with auto-scaling
4. **Phase 8+**: Multi-region for Turkish universities
