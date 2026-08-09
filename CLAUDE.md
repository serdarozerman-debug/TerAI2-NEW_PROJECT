# TerAI2 Development Environment

## Project Initialization
- **Mission**: AI Psychology Simulator for Turkish psychology students
- **Status**: Phase 1 ✅ (Foundation complete), Phase 2 🚀 (In progress)
- **Repository**: https://github.com/serdarozerman-debug/TerAI2-NEW_PROJECT

## Catalyst Project Structure
```
.catalyst/
├── main/
│   ├── mission.md          ← Project vision, problem, solution
│   ├── roadmap.md          ← 8-phase implementation plan
│   └── tech-stack.md       ← Technology decisions + rationale
├── specs/                  ← Active specification branches
├── completed/              ← Archived completed specs
```

## Active Specs (Use with /forge-spec)
Next specs to implement:
1. **Ekol Kernels** — Behavioral decision trees for 5 therapeutic approaches
2. **Session FSM** — Finite state machine for student-AI session management
3. **Micro-skill Labeling** — Real-time behavioral metrics collection

## Tech Stack Summary
| Layer | Tech | Version |
|-------|------|---------|
| Frontend | Next.js | 14.2.35 |
| Backend | FastAPI | 0.109.0 |
| Database | PostgreSQL | 15 |
| Cache | Redis | 7 |
| LLM | GPT-4 Turbo | API |
| Speech | Whisper + ElevenLabs | Latest |
| CI/CD | GitHub Actions | Cloud |
| Containers | Docker | Compose 3.8 |

## Key Directories
```
/Users/serdarozerman/NEW_PROJECT/
├── frontend/               ← Next.js student UI
│   ├── app/              ← App router
│   ├── store/            ← Redux slices
│   ├── components/       ← React components
│   └── __tests__/        ← Jest tests
├── backend/              ← FastAPI server
│   ├── app/              ← FastAPI app
│   ├── tests/            ← Pytest tests
│   └── requirements.txt  ← Dependencies
├── .github/workflows/    ← GitHub Actions CI/CD
├── docker-compose.yml    ← Local dev environment
├── .catalyst/            ← Catalyst project files
└── docs/                 ← Documentation
```

## Workflow Commands (for Warp/Claude Code)

### Start New Spec
```bash
/catalyze-spec "Implement Ekol Kernels with behavior trees for 5 therapeutic approaches"
```

### Implement Spec
```bash
/forge-spec @ekol-kernels
```

### Validate Quality
```bash
/audit-spec @ekol-kernels
```

### Finalize & Archive
```bash
/seal-spec @ekol-kernels
```

## Development Rules
1. **Branch Strategy**: Feature branches from `develop`, PRs to `master` for releases
2. **Commits**: Include co-author line: `Co-Authored-By: Oz <oz-agent@warp.dev>`
3. **Testing**: All code requires >80% coverage (frontend) + pytest (backend)
4. **CI/CD**: GitHub Actions tests on every push, deploys on merge to `master`
5. **Database**: Use Alembic migrations, never manual SQL in production
6. **Secrets**: All API keys in GitHub Secrets, never in code
7. **Docker**: Multi-stage builds, run as non-root users
8. **TypeScript**: Strict mode enabled, no `any` types
9. **Documentation**: Keep README, architecture docs, and Catalyst specs in sync

## Phase 2 Implementation Checklist
- [ ] Create `/catalyze-spec` for Ekol Kernels
- [ ] Create `/catalyze-spec` for Session FSM
- [ ] Create `/catalyze-spec` for Micro-skill Labeling
- [ ] Run `/forge-spec @ekol-kernels` to implement
- [ ] Run `/forge-spec @session-fsm` to implement
- [ ] Run `/audit-spec` on all specs
- [ ] Merge to master and tag v0.2.0

## Important Links
- **Repository**: https://github.com/serdarozerman-debug/TerAI2-NEW_PROJECT
- **Mission Doc**: `.catalyst/main/mission.md`
- **Roadmap**: `.catalyst/main/roadmap.md`
- **Tech Stack**: `.catalyst/main/tech-stack.md`
- **Deployment Guide**: `docs/DEPLOYMENT.md`
- **Pipeline Summary**: `PIPELINE_SUMMARY.md`

## Notes for Next Session
- Phase 1 foundation complete with full CI/CD pipeline
- GitHub Actions workflow is live and testing (all green)
- Docker images building to GHCR on push
- Ready to start Phase 2 Ekol Kernels implementation
- Use `/catalyze-spec` and `/forge-spec` commands to proceed with spec-driven development
