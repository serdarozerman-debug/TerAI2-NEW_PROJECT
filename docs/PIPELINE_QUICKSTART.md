# TerAI2 Deployment Pipeline — Quick Start

## What's Included

Your TerAI2 repository now has a complete, production-ready CI/CD pipeline that automatically tests, builds, and deploys your application.

### ✅ GitHub Actions Workflow (`ci-cd.yml`)

**Automatic triggers:**
- On push to `master`, `develop`, or `staging` branches
- On pull requests to `master` or `develop`

**Jobs included:**
1. **Frontend Tests** (Node 18.x, 20.x)
   - TypeScript type checking
   - ESLint linting
   - Jest unit tests
   - Code coverage to Codecov

2. **Backend Tests** (Python 3.10, 3.11)
   - Services: PostgreSQL 15, Redis 7
   - MyPy type checking
   - Black formatting check
   - Flake8 linting
   - Pytest with coverage
   - Code coverage to Codecov

3. **Docker Image Builds**
   - Multi-stage optimized builds
   - Push to GitHub Container Registry (GHCR)
   - Smart tagging (branch, SHA, version, latest)
   - Layer caching for faster builds

4. **Staging Deployment** (on `develop` push)
   - Automatic SSH deployment
   - Database migrations (Alembic)
   - Health checks
   - Environment: staging.terai2.example.com

5. **Production Deployment** (on `master` push)
   - GitHub Deployment tracking
   - Blue-green deployment pattern
   - Database migrations
   - Health checks
   - Multi-replica scaling (3 replicas)
   - Environment: terai2.example.com

6. **Security Scanning**
   - Trivy: Vulnerability scanning
   - TruffleHog: Secret detection
   - Results to GitHub Security tab

7. **Notifications**
   - Slack on failure (optional)
   - GitHub built-in notifications

## Quick Setup (5 minutes)

### Step 1: Enable GitHub Actions
Your repository already has the workflow. Just push to trigger:

```bash
git push origin master
```

Check: https://github.com/serdarozerman-debug/TerAI2-NEW_PROJECT/actions

### Step 2: Configure Secrets (for deployments)

Go to: **Settings → Secrets and variables → Actions**

**For Staging:**
```
STAGING_HOST = your-staging-server.com
STAGING_USER = deploy
STAGING_DEPLOY_KEY = (your SSH private key)
```

**For Production:**
```
PRODUCTION_HOST = your-production-server.com
PRODUCTION_USER = deploy
PRODUCTION_DEPLOY_KEY = (your SSH private key)
```

**Optional:**
```
SLACK_WEBHOOK = https://hooks.slack.com/services/YOUR/WEBHOOK
```

### Step 3: Create Staging/Production Branches

```bash
# Staging (develop branch)
git checkout -b develop
git push -u origin develop

# Production uses master (already exists)
```

## Docker Images

### Frontend Image
- **Location**: `frontend/Dockerfile`
- **Base**: Node 20 Alpine (multi-stage build)
- **Size**: ~150MB (optimized)
- **Port**: 3000
- **Health check**: HTTP endpoint

### Backend Image
- **Location**: `backend/Dockerfile`
- **Base**: Python 3.11 Slim
- **Size**: ~400MB (with Whisper, TTS libs)
- **Port**: 8000
- **Health check**: API endpoint

## Environment Files

### Staging (`.env.staging.example`)
Copy and customize:
```bash
cp .env.staging.example .env.staging
# Fill in: DB credentials, API keys, domains
```

### Production (`.env.production.example`)
Copy and customize:
```bash
cp .env.production.example .env.production
# Fill in: Strong passwords, production API keys, domains
```

## Docker Compose Files

### Local Development
```bash
docker-compose up  # Uses docker-compose.yml (included with Phase 1)
```

### Staging Deployment
```bash
docker-compose -f docker-compose.staging.yml up -d
# Services: PostgreSQL, Redis, Frontend, Backend, Nginx
```

### Production Deployment
```bash
docker-compose -f docker-compose.prod.yml up -d
# Services: PostgreSQL, Redis, Frontend (2x), Backend (3x), Nginx, Prometheus, Grafana
```

## Deployment Workflow

### To Staging
```bash
git checkout develop
git commit -m "Feature: add something"
git push origin develop
# ↓ GitHub Actions automatically deploys to staging
# Check: https://staging.terai2.example.com
```

### To Production
```bash
git checkout master
git merge develop  # or pull from develop
git push origin master
# ↓ GitHub Actions automatically deploys to production
# Check: https://terai2.example.com
```

## Monitoring

### GitHub Actions
- Go to: **Actions tab**
- View workflow runs
- Check logs for debugging

### Production Dashboard (Grafana)
- URL: `https://monitoring.terai2.example.com`
- Metrics: Response time, error rates, DB connections
- Credentials: In `.env.production`

### Logs
```bash
# SSH to production server
ssh deploy@production.com
cd /opt/terai2

# View logs
docker-compose -f docker-compose.prod.yml logs -f backend
docker-compose -f docker-compose.prod.yml logs -f frontend
```

## Troubleshooting

### Workflow Fails
1. Check GitHub Actions logs
2. Common issues:
   - Secrets not configured
   - SSH keys invalid
   - Server not accessible
   - Insufficient disk space

### Deployment Fails
1. SSH to server: `ssh deploy@server`
2. Check Docker: `docker ps`, `docker logs container_id`
3. Check services: `docker-compose -f docker-compose.prod.yml ps`
4. Rollback: `git revert HEAD && git push origin master`

## Best Practices

✅ **Do:**
- Keep secrets in GitHub Secrets, never in code
- Use semantic versioning for releases
- Test features on `develop` before promoting to `master`
- Regular database backups (automated in prod)
- Monitor health checks in production
- Use feature branches for development

❌ **Don't:**
- Push secrets to repository
- Deploy directly (always use CI/CD)
- Mix staging and production credentials
- Commit `.env` files (use `.env.example`)
- Disable health checks

## Cost Optimization

- **Image caching**: Reuses layers between builds (~50% time saved)
- **Multi-stage builds**: Smaller final images
- **Resource limits**: CPU/memory constraints in compose files
- **Log rotation**: 10MB max per file, 3 files max

## Security

- ✅ Non-root users in containers
- ✅ Secrets scanning in every push
- ✅ Vulnerability scanning (Trivy)
- ✅ Health checks prevent broken deployments
- ✅ SSL/TLS required in production
- ✅ SSH key-based deployment (no passwords)

## Next Steps

1. **Setup servers** (see `docs/DEPLOYMENT.md`)
2. **Configure GitHub Secrets** (5 min)
3. **Create `develop` branch** (for staging)
4. **Test workflow** (push to develop, watch Actions)
5. **Enable Slack notifications** (optional)
6. **Setup monitoring** (Prometheus + Grafana)
7. **Create backup plan** (database snapshots)

## Full Documentation

See `docs/DEPLOYMENT.md` for:
- Detailed architecture
- Server setup (SSH keys, Docker, etc.)
- SSL certificate configuration
- Database backup procedures
- Scaling instructions
- Troubleshooting guide
- Rollback procedures

## Support

- GitHub Actions Docs: https://docs.github.com/en/actions
- Docker Docs: https://docs.docker.com
- Questions? Check the CI/CD workflow logs in GitHub Actions
