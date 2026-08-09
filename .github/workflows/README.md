# GitHub Actions Workflows

## CI/CD Pipeline

**File**: `ci-cd.yml`

Complete automated testing, building, and deployment pipeline for TerAI2.

### Triggers
- Push to `master`, `develop`, or `staging` branches
- Pull requests to `master` or `develop`

### Jobs (7 Total)
1. **frontend-test**: TypeScript, ESLint, Jest (Node 18.x, 20.x)
2. **backend-test**: MyPy, Black, Flake8, Pytest (Python 3.10, 3.11)
3. **build-images**: Docker builds to GitHub Container Registry
4. **deploy-staging**: Auto-deployment to staging (develop branch)
5. **deploy-production**: Auto-deployment to production (master branch)
6. **security-scan**: Trivy + TruffleHog scanning
7. **notify**: Slack notifications on failure

### Configuration

See `PIPELINE_SUMMARY.md` in repository root for complete documentation.

### Quick Start

1. Add GitHub Secrets (Settings → Actions):
   - `STAGING_HOST`, `STAGING_USER`, `STAGING_DEPLOY_KEY`
   - `PRODUCTION_HOST`, `PRODUCTION_USER`, `PRODUCTION_DEPLOY_KEY`
   - `SLACK_WEBHOOK` (optional)

2. Push to trigger:
   ```bash
   git push origin develop    # Deploy to staging
   git push origin master     # Deploy to production
   ```

3. Monitor in: Actions → TerAI2 CI/CD Pipeline

### Documentation

- `docs/DEPLOYMENT.md` - Detailed setup guide
- `docs/PIPELINE_QUICKSTART.md` - 5-minute quick start
- `PIPELINE_SUMMARY.md` - Complete overview
