# TerAI2 Deployment Guide

This guide covers setting up automated testing, building Docker images, and deploying TerAI2 to staging and production environments.

## Architecture Overview

```
GitHub Repository
    ↓
CI/CD Pipeline (GitHub Actions)
    ├── Frontend Tests (Node 18.x, 20.x)
    ├── Backend Tests (Python 3.10, 3.11)
    ├── Build Docker Images
    ├── Deploy to Staging (develop branch)
    ├── Deploy to Production (master branch)
    ├── Security Scanning
    └── Notifications
```

## Prerequisites

### Local Development
- Node.js 18+ (for frontend)
- Python 3.10+ (for backend)
- Docker and Docker Compose
- Git

### Production Infrastructure
- Linux server (Ubuntu 20.04+ recommended) with Docker Engine and Docker Compose
- SSH access configured
- DNS pointing to server IPs
- SSL certificates (Let's Encrypt recommended)
- GitHub Deploy Keys configured

## Branch Strategy

- **`master`**: Production releases (stable, tested code)
- **`develop`**: Staging releases (bleeding edge features)
- **`feature/*`**: Feature branches (PR-based development)
- **`staging`**: Emergency hotfixes for staging only

## GitHub Actions Workflow

### 1. Frontend Testing
Runs on Node 18.x and 20.x:
- Dependency installation
- TypeScript type checking
- ESLint code linting
- Jest unit tests with coverage
- Coverage reports to Codecov

### 2. Backend Testing
Runs on Python 3.10 and 3.11 with PostgreSQL and Redis:
- Dependency installation
- MyPy type checking
- Black code formatting check
- Flake8 linting
- Pytest unit tests with coverage
- Coverage reports to Codecov

### 3. Docker Image Building
Builds and pushes images to GitHub Container Registry (GHCR):
- **Frontend image**: Multi-stage build optimized for production
- **Backend image**: Python wheels for faster builds

Image tags include:
- Branch name (e.g., `develop`, `master`)
- Git SHA (short hash with branch prefix)
- Semantic version tags
- `latest` tag for default branch

### 4. Staging Deployment
Triggered on pushes to `develop` branch:
- Deploys via SSH to staging server
- Pulls latest images from GHCR
- Runs database migrations (Alembic)
- Health checks with 30-second timeout

### 5. Production Deployment
Triggered on pushes to `master` branch:
- Creates GitHub Deployment record
- Deploys via SSH to production server
- Runs database migrations
- Health checks
- Updates deployment status

### 6. Security Scanning
Runs on every push:
- **Trivy**: Filesystem and dependency vulnerability scanning
- **TruffleHog**: Secret detection
- Results uploaded to GitHub Security tab

### 7. Notifications
- Slack notifications on deployment failures (optional)
- Email notifications via GitHub

## Local Deployment Setup

### 1. Create Deploy User (on target server)

```bash
# SSH into your server
ssh your_server

# Create deploy user
sudo useradd -m -s /bin/bash deploy
sudo usermod -aG docker deploy

# Create SSH directory
sudo mkdir -p /home/deploy/.ssh
sudo chmod 700 /home/deploy/.ssh
```

### 2. Generate SSH Deploy Key

```bash
# On your local machine
ssh-keygen -t ed25519 -f terai2_deploy_key -C "terai2-deploy"

# Add public key to server's authorized_keys
cat terai2_deploy_key.pub | ssh deploy@your_server "cat >> ~/.ssh/authorized_keys"

# Set permissions
ssh deploy@your_server "chmod 600 ~/.ssh/authorized_keys"
```

### 3. Add Secrets to GitHub Repository

Go to: Settings → Secrets and variables → Actions

**For Staging:**
- `STAGING_HOST`: your_staging_server.com
- `STAGING_USER`: deploy
- `STAGING_DEPLOY_KEY`: (contents of terai2_deploy_key)

**For Production:**
- `PRODUCTION_HOST`: your_production_server.com
- `PRODUCTION_USER`: deploy
- `PRODUCTION_DEPLOY_KEY`: (contents of terai2_deploy_key)

**Optional:**
- `SLACK_WEBHOOK`: For Slack notifications on failures

### 4. Server Setup

```bash
# SSH to server as deploy user
ssh deploy@your_server

# Create project directory
mkdir -p /opt/terai2
cd /opt/terai2

# Clone repository
git clone https://github.com/serdarozerman-debug/TerAI2-NEW_PROJECT.git .

# Create required directories
mkdir -p nginx/certs backups monitoring/grafana/{dashboards,datasources}

# Copy environment files
cp .env.staging.example .env.staging
cp .env.production.example .env.production

# Edit environment files with actual values
nano .env.staging
nano .env.production
```

### 5. Configure Nginx

Create `nginx/staging.conf` and `nginx/prod.conf`:

```nginx
# nginx/staging.conf
upstream frontend {
  server frontend:3000;
}

upstream backend {
  server backend:8000;
}

server {
  listen 80;
  server_name staging.terai2.example.com staging-api.terai2.example.com;
  
  # Redirect HTTP to HTTPS
  return 301 https://$server_name$request_uri;
}

server {
  listen 443 ssl http2;
  server_name staging.terai2.example.com;
  
  ssl_certificate /etc/nginx/certs/staging.crt;
  ssl_certificate_key /etc/nginx/certs/staging.key;
  
  location / {
    proxy_pass http://frontend;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
  }
}

server {
  listen 443 ssl http2;
  server_name staging-api.terai2.example.com;
  
  ssl_certificate /etc/nginx/certs/staging.crt;
  ssl_certificate_key /etc/nginx/certs/staging.key;
  
  location / {
    proxy_pass http://backend;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
  }
}
```

### 6. SSL Certificates

Using Let's Encrypt with Certbot:

```bash
# Install Certbot
sudo apt-get update && sudo apt-get install -y certbot python3-certbot-nginx

# Generate certificates
sudo certbot certonly --standalone -d staging.terai2.example.com -d staging-api.terai2.example.com

# Copy certificates to project
sudo cp /etc/letsencrypt/live/staging.terai2.example.com/fullchain.pem nginx/certs/staging.crt
sudo cp /etc/letsencrypt/live/staging.terai2.example.com/privkey.pem nginx/certs/staging.key
sudo chown deploy:deploy nginx/certs/*

# Auto-renewal (certbot handles this)
```

### 7. Start Services

```bash
# Load staging environment variables
export $(cat .env.staging | xargs)

# Start services
docker-compose -f docker-compose.staging.yml up -d

# Check status
docker-compose -f docker-compose.staging.yml ps
docker-compose -f docker-compose.staging.yml logs -f
```

## Triggering Deployments

### Manual Deployments

Push to branches to trigger automated deployments:

```bash
# Deploy to staging
git checkout develop
git pull
git commit -m "Feature: add something"
git push origin develop

# Deploy to production
git checkout master
git pull
git merge develop
git push origin master
```

### Monitoring Deployments

Monitor workflow progress in GitHub:
- Go to Actions tab
- Check workflow runs
- View logs for debugging

## Production Monitoring

### Metrics and Logs

Access Grafana dashboard:
- URL: `https://monitoring.terai2.example.com`
- Default credentials in `.env.production`

View application metrics:
- Response times
- Error rates
- Database connection pools
- Redis memory usage

### Database Backups

```bash
# Manual backup
docker-compose -f docker-compose.prod.yml exec postgres pg_dump -U $DB_USER $DB_NAME > /opt/terai2/backups/backup_$(date +%Y%m%d_%H%M%S).sql

# Automated backup (add to crontab)
0 2 * * * docker-compose -f docker-compose.prod.yml exec postgres pg_dump -U $DB_USER $DB_NAME > /opt/terai2/backups/backup_$(date +\%Y\%m\%d).sql
```

### Scaling

For production, adjust replicas in `docker-compose.prod.yml`:

```yaml
backend:
  deploy:
    replicas: 5  # Increase from 3
```

Then redeploy:

```bash
docker-compose -f docker-compose.prod.yml up -d --remove-orphans
```

## Troubleshooting

### Deployment Fails

1. Check GitHub Actions logs
2. SSH to server and check Docker logs:
   ```bash
   docker-compose -f docker-compose.staging.yml logs -f backend
   docker-compose -f docker-compose.staging.yml logs -f frontend
   ```

### Services Won't Start

```bash
# Check service health
docker-compose -f docker-compose.prod.yml ps

# Restart specific service
docker-compose -f docker-compose.prod.yml restart backend

# Full restart
docker-compose -f docker-compose.prod.yml restart
```

### Database Migration Issues

```bash
# Connect to database
docker-compose -f docker-compose.prod.yml exec postgres psql -U $DB_USER -d $DB_NAME

# Check Alembic status
docker-compose -f docker-compose.prod.yml exec backend alembic current
```

### SSL Certificate Issues

```bash
# Check certificate expiration
openssl x509 -in nginx/certs/staging.crt -text -noout | grep -A 2 "Validity"

# Renew certificate
sudo certbot renew

# Copy renewed certificate
sudo cp /etc/letsencrypt/live/staging.terai2.example.com/fullchain.pem nginx/certs/staging.crt
```

## Rollback Procedure

If deployment fails and you need to rollback:

```bash
# SSH to server
ssh deploy@production_server

# Rollback Docker images to previous version
docker pull ghcr.io/serdarozerman-debug/terai2-new_project/terai2-backend:master~1
docker tag ghcr.io/serdarozerman-debug/terai2-new_project/terai2-backend:master~1 ghcr.io/serdarozerman-debug/terai2-new_project/terai2-backend:latest

# Restart services
docker-compose -f docker-compose.prod.yml up -d

# Verify health
curl https://terai2.example.com/api/health
```

Or revert commit and push to master:

```bash
git revert HEAD
git push origin master
```

## Cost Optimization

1. **Image Caching**: Leverage Docker layer caching in CI/CD
2. **Resource Limits**: Set memory and CPU limits per service
3. **Log Rotation**: Limit log file sizes (configured in compose files)
4. **Database**: Use connection pooling in backend
5. **CDN**: Consider adding CloudFront/Cloudflare for static assets

## Security Checklist

- [ ] SSH keys rotated regularly
- [ ] Secrets encrypted in GitHub
- [ ] Database passwords strong and unique
- [ ] CORS properly configured
- [ ] SSL certificates valid and auto-renewing
- [ ] Regular security scans passing
- [ ] No secrets in Docker images
- [ ] Non-root users in containers
- [ ] Health checks configured
- [ ] Rate limiting enabled
- [ ] DDOS protection enabled

## Support and Documentation

- GitHub Actions: https://docs.github.com/actions
- Docker Compose: https://docs.docker.com/compose
- Nginx: https://nginx.org/en/docs
- PostgreSQL: https://www.postgresql.org/docs
- Let's Encrypt: https://letsencrypt.org/docs
