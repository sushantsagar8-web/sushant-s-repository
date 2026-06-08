# LawShots India - System Architecture

## 1. High-Level Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           CLIENT LAYER                                   │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌──────────────┐              ┌──────────────┐                         │
│  │   Android    │              │     iOS      │                         │
│  │     App      │              │     App      │                         │
│  │   (Flutter)  │              │   (Future)   │                         │
│  └──────┬───────┘              └──────┬───────┘                         │
│         │                             │                                  │
│         └─────────────┬───────────────┘                                  │
│                       │                                                  │
│                       ▼                                                  │
│              ┌────────────────┐                                          │
│              │  Firebase CDN  │                                          │
│              │  (Static Assets)│                                         │
│              └────────────────┘                                          │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
                               │
                               │ HTTPS/WSS
                               ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                          API GATEWAY LAYER                               │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│         ┌──────────────────────────────────────────────────┐            │
│         │           Kong API Gateway / NGINX               │            │
│         │  - Rate Limiting  - Authentication  - Routing    │            │
│         └──────────────────────────────────────────────────┘            │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                        APPLICATION LAYER                                 │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐    │
│  │                    FastAPI Backend Services                      │    │
│  │                                                                  │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │    │
│  │  │   Auth       │  │   Content    │  │    User      │          │    │
│  │  │   Service    │  │   Service    │  │   Service    │          │    │
│  │  └──────────────┘  └──────────────┘  └──────────────┘          │    │
│  │                                                                  │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │    │
│  │  │   Search     │  │  Bookmark    │  │  Notification│          │    │
│  │  │   Service    │  │   Service    │  │   Service    │          │    │
│  │  └──────────────┘  └──────────────┘  └──────────────┘          │    │
│  │                                                                  │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │    │
│  │  │   Feed       │  │  Analytics   │  │   Admin      │          │    │
│  │  │   Service    │  │   Service    │  │   Service    │          │    │
│  │  └──────────────┘  └──────────────┘  └──────────────┘          │    │
│  │                                                                  │    │
│  └─────────────────────────────────────────────────────────────────┘    │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                         AI/ML LAYER                                      │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐    │
│  │                   AI Processing Pipeline                        │    │
│  │                                                                  │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │    │
│  │  │  Collection  │  │Summarization │  │Classification│          │    │
│  │  │   Workers    │  │   (Llama/Qwen)│  │   Workers    │          │    │
│  │  └──────────────┘  └──────────────┘  └──────────────┘          │    │
│  │                                                                  │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │    │
│  │  │Translation   │  │  Reel        │  │Recommendation│          │    │
│  │  │  (EN↔HI)     │  │  Generator   │  │   Engine     │          │    │
│  │  └──────────────┘  └──────────────┘  └──────────────┘          │    │
│  │                                                                  │    │
│  └─────────────────────────────────────────────────────────────────┘    │
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐    │
│  │              Model Serving (vLLM / TGI)                         │    │
│  │         - Qwen-72B  - Llama-3-70B  - Mistral-Large              │    │
│  └─────────────────────────────────────────────────────────────────┘    │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                          DATA LAYER                                      │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐                 │
│  │  PostgreSQL  │  │Elasticsearch │  │    Redis     │                 │
│  │  (Primary DB)│  │  (Search)    │  │   (Cache)    │                 │
│  └──────────────┘  └──────────────┘  └──────────────┘                 │
│                                                                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐                 │
│  │    AWS S3    │  │  PostgreSQL  │  │   Kafka      │                 │
│  │  (Media Store)│  │  (Read Replica)│  │(Message Queue)│              │
│  └──────────────┘  └──────────────┘  └──────────────┘                 │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                     EXTERNAL INTEGRATIONS                                │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐                 │
│  │   Firebase   │  │  Payment     │  │   Email      │                 │
│  │  Auth/FCM    │  │  Gateway     │  │   Service    │                 │
│  └──────────────┘  └──────────────┘  └──────────────┘                 │
│                                                                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐                 │
│  │   Web        │  │   RSS        │  │   Court      │                 │
│  │   Scrapers   │  │   Feeds      │  │   APIs       │                 │
│  └──────────────┘  └──────────────┘  └──────────────┘                 │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Component Details

### 2.1 Client Layer

#### Android App (Flutter)
**Technology Stack:**
- Flutter 3.x (Dart)
- State Management: Riverpod
- Local Database: Hive/Sqflite
- Network: Dio + Retrofit
- Audio: just_audio
- Video: video_player
- Push Notifications: firebase_messaging

**Key Modules:**
```
lib/
├── main.dart
├── core/
│   ├── constants/
│   ├── theme/
│   ├── utils/
│   └── network/
├── data/
│   ├── models/
│   ├── repositories/
│   └── datasources/
├── domain/
│   ├── entities/
│   ├── repositories/
│   └── usecases/
├── presentation/
│   ├── screens/
│   ├── widgets/
│   └── providers/
└── services/
    ├── auth_service.dart
    ├── content_service.dart
    └── notification_service.dart
```

---

### 2.2 API Gateway Layer

**Technology:** Kong API Gateway / NGINX

**Responsibilities:**
- Request routing to microservices
- Rate limiting (100 req/min per user)
- JWT validation
- SSL termination
- Request/response logging
- CORS handling
- Compression (gzip)

**Configuration Example:**
```yaml
# kong.yml
services:
  - name: auth-service
    url: http://auth-service:8000
    routes:
      - paths: ["/api/v1/auth"]
  
  - name: content-service
    url: http://content-service:8000
    routes:
      - paths: ["/api/v1/content"]
  
  - name: search-service
    url: http://search-service:8000
    routes:
      - paths: ["/api/v1/search"]

plugins:
  - name: rate-limiting
    config:
      minute: 100
      policy: redis
  - name: jwt
    config:
      key_claim_name: sub
      secret_is_base64: false
  - name: cors
    config:
      origins: ["*"]
```

---

### 2.3 Application Layer (FastAPI Backend)

**Technology Stack:**
- Python 3.11+
- FastAPI
- SQLAlchemy (ORM)
- Pydantic (Validation)
- Celery (Task Queue)
- Redis (Broker)

**Service Architecture:**

#### Auth Service
```python
# Endpoints:
POST   /api/v1/auth/register
POST   /api/v1/auth/login
POST   /api/v1/auth/logout
POST   /api/v1/auth/refresh
POST   /api/v1/auth/forgot-password
PUT    /api/v1/auth/change-password
GET    /api/v1/auth/me
```

#### Content Service
```python
# Endpoints:
GET    /api/v1/content/feed
GET    /api/v1/content/{id}
GET    /api/v1/content/category/{category}
GET    /api/v1/content/source/{source}
POST   /api/v1/content/admin/create
PUT    /api/v1/content/admin/{id}/update
DELETE /api/v1/content/admin/{id}/delete
POST   /api/v1/content/{id}/share
GET    /api/v1/content/trending
GET    /api/v1/content/latest
```

#### Search Service
```python
# Endpoints:
GET    /api/v1/search?q={query}
GET    /api/v1/search/suggestions?q={query}
GET    /api/v1/search/advanced
POST   /api/v1/search/history
GET    /api/v1/search/history
DELETE /api/v1/search/history
```

#### Bookmark Service
```python
# Endpoints:
GET    /api/v1/bookmarks
POST   /api/v1/bookmarks
DELETE /api/v1/bookmarks/{id}
GET    /api/v1/bookmarks/folders
POST   /api/v1/bookmarks/folders
PUT    /api/v1/bookmarks/folders/{id}
DELETE /api/v1/bookmarks/folders/{id}
POST   /api/v1/bookmarks/export
```

#### Notification Service
```python
# Endpoints:
GET    /api/v1/notifications
PUT    /api/v1/notifications/{id}/read
PUT    /api/v1/notifications/read-all
GET    /api/v1/notifications/preferences
PUT    /api/v1/notifications/preferences
POST   /api/v1/notifications/test
```

#### Feed Service (Personalization)
```python
# Endpoints:
GET    /api/v1/feed/personalized
GET    /api/v1/feed/topics
POST   /api/v1/feed/topics/{topic}/follow
DELETE /api/v1/feed/topics/{topic}/unfollow
GET    /api/v1/feed/history
POST   /api/v1/feed/interaction
```

#### Admin Service
```python
# Endpoints:
GET    /api/v1/admin/dashboard
GET    /api/v1/admin/users
GET    /api/v1/admin/content/pending
POST   /api/v1/admin/content/{id}/approve
POST   /api/v1/admin/content/{id}/reject
GET    /api/v1/admin/analytics
POST   /api/v1/admin/notifications/broadcast
GET    /api/v1/admin/sources
POST   /api/v1/admin/sources
PUT    /api/v1/admin/sources/{id}
```

---

### 2.4 AI/ML Layer

#### Content Collection Workers
```python
# Technologies:
- Scrapy (Web scraping)
- feedparser (RSS parsing)
- requests-html (Dynamic content)
- Playwright (JavaScript rendering)

# Sources monitored:
- Supreme Court RSS
- High Court websites
- PIB feeds
- Legal news portals
- Newspaper legal sections
```

#### Summarization Pipeline
```python
# Model Options:
- Qwen-72B-Instruct (Primary)
- Llama-3-70B-Instruct (Fallback)
- Mistral-Large (Alternative)

# Prompt Template:
"""
You are a legal expert summarizing Indian legal news.
Generate three summaries of different lengths.

Original Text: {text}

Instructions:
1. Create a 30-word summary (headline style)
2. Create a 60-word summary (standard)
3. Create a 120-word summary (detailed)
4. Extract 5-7 keywords
5. Assign category from: [Supreme Court, High Court, Constitutional, Criminal, Civil, Corporate, Tax, Arbitration, Tech Law, Data Privacy, Environment, International]
6. Identify court/authority mentioned
7. Extract date of judgment/event

Output JSON format.
Never invent facts. Always preserve accuracy.
"""
```

#### Translation Pipeline
```python
# English ↔ Hindi Translation
# Models:
- IndicTrans2 (Primary)
- AI4Bharat Bhashini
- Google Translate API (Fallback)

# Quality Checks:
- Legal terminology consistency
- Proper noun preservation
- Citation format maintenance
```

#### Recommendation Engine
```python
# Algorithm: Hybrid (Collaborative + Content-based)

# Features:
- User embeddings (latent factors)
- Article embeddings (BERT-based)
- Context features (time, device, location)
- Historical interactions

# Model:
- Matrix Factorization (ALS)
- Neural Collaborative Filtering
- Two-tower architecture for candidate generation
- XGBoost for ranking

# Real-time Updates:
- Redis for user session tracking
- Streaming updates via Kafka
- Batch retraining daily
```

#### Legal Reels Generator
```python
# Pipeline:
1. Script Generation (LLM)
   - 30/60/90 second versions
   - Hook, body, conclusion structure

2. Voice Synthesis
   - Coqui TTS / ElevenLabs
   - Indian English accent
   - Hindi voice option

3. Subtitle Generation
   - Whisper for alignment
   - SRT/VTT output

4. Visual Assembly
   - MoviePy / FFmpeg
   - Templates for different categories
   - Court icons, timelines, infographics

5. Rendering
   - GPU-accelerated encoding
   - H.264 codec
   - 1080x1920 resolution (9:16 aspect ratio)
```

---

### 2.5 Data Layer

#### PostgreSQL Schema (Primary Database)
```sql
-- Core Tables:
users
user_profiles
user_preferences
user_subscriptions

articles
article_versions
article_sources
article_categories
article_tags

bookmarks
bookmark_folders

notifications
notification_preferences

sources
source_credentials

admin_users
admin_actions

subscriptions
payments
subscription_plans

analytics_events
content_metrics
user_metrics
```

#### Elasticsearch Indices
```json
// Articles Index
{
  "index": "articles",
  "mappings": {
    "properties": {
      "title": {"type": "text", "analyzer": "english"},
      "summary_60": {"type": "text"},
      "summary_120": {"type": "text"},
      "content": {"type": "text"},
      "category": {"type": "keyword"},
      "tags": {"type": "keyword"},
      "court": {"type": "keyword"},
      "judge_names": {"type": "keyword"},
      "case_name": {"type": "text"},
      "statutes": {"type": "keyword"},
      "published_at": {"type": "date"},
      "source": {"type": "keyword"},
      "language": {"type": "keyword"},
      "location": {"type": "geo_point"}
    }
  }
}

// Users Index (for recommendations)
{
  "index": "users",
  "mappings": {
    "properties": {
      "user_id": {"type": "keyword"},
      "interests": {"type": "keyword"},
      "reading_history": {"type": "nested"},
      "embedding": {"type": "dense_vector", "dims": 768}
    }
  }
}
```

#### Redis Cache Structure
```python
# Cache Keys Pattern:
cache:user:{user_id}:profile              # TTL: 1 hour
cache:user:{user_id}:preferences          # TTL: 1 hour
cache:article:{article_id}                # TTL: 24 hours
cache:feed:{user_id}:personalized         # TTL: 5 minutes
cache:feed:trending                       # TTL: 15 minutes
cache:search:suggestions:{prefix}         # TTL: 1 hour
cache:rate_limit:{user_id}                # TTL: 1 minute
cache:session:{session_id}                # TTL: 7 days
```

#### AWS S3 Bucket Structure
```
lawshots-media/
├── articles/
│   ├── {year}/
│   │   ├── {month}/
│   │   │   ├── {article_id}/
│   │   │   │   ├── images/
│   │   │   │   ├── documents/
│   │   │   │   └── audio/
├── reels/
│   ├── {date}/
│   │   ├── {reel_id}.mp4
│   │   └── {reel_id}_subtitles.vtt
├── thumbnails/
│   ├── articles/
│   └── reels/
├── user-uploads/
│   └── {user_id}/
└── static/
    ├── logos/
    ├── icons/
    └── templates/
```

#### Kafka Topics
```python
# Event Streaming:
topics:
  - article.created
  - article.published
  - article.updated
  - user.registered
  - user.login
  - user.interaction
  - notification.send
  - analytics.track
  - ai.processing.request
  - ai.processing.complete
  - reel.generation.request
  - reel.generation.complete
```

---

## 3. Infrastructure Architecture

### 3.1 Kubernetes Cluster Design

```yaml
# Namespace Structure:
namespaces:
  - lawshots-production
  - lawshots-staging
  - lawshots-ai
  - lawshots-monitoring

# Production Cluster:
cluster:
  name: lawshots-prod
  region: ap-south-1 (Mumbai)
  node_pools:
    - name: general-purpose
      instance_type: m5.xlarge
      min_nodes: 3
      max_nodes: 10
      autoscaling: true
    
    - name: memory-optimized
      instance_type: r5.xlarge
      min_nodes: 2
      max_nodes: 5
      autoscaling: true
    
    - name: gpu-workers
      instance_type: g4dn.xlarge
      min_nodes: 1
      max_nodes: 3
      autoscaling: true
      taints:
        - key: nvidia.com/gpu
          effect: NoSchedule
```

### 3.2 Deployment Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      AWS Mumbai Region                       │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │                  VPC (10.0.0.0/16)                    │   │
│  │                                                       │   │
│  │  ┌─────────────────┐    ┌─────────────────┐          │   │
│  │  │  Public Subnet  │    │  Private Subnet │          │   │
│  │  │  - ALB          │    │  - EKS Nodes    │          │   │
│  │  │  - NAT Gateway  │    │  - RDS          │          │   │
│  │  │  - Bastion      │    │  - ElastiCache  │          │   │
│  │  └─────────────────┘    │  - MSK (Kafka)  │          │   │
│  │                         │  - ES Domain    │          │   │
│  │                         └─────────────────┘          │   │
│  │                                                       │   │
│  │  ┌─────────────────────────────────────────────────┐ │   │
│  │  │              EKS Cluster                         │ │   │
│  │  │                                                  │ │   │
│  │  │  ┌──────────────────────────────────────────┐   │ │   │
│  │  │  │            Workloads                      │   │ │   │
│  │  │  │                                           │   │ │   │
│  │  │  │  ┌─────────┐  ┌─────────┐  ┌─────────┐  │   │ │   │
│  │  │  │  │  Auth   │  │Content  │  │  User   │  │   │ │   │
│  │  │  │  │ Service │  │ Service │  │ Service │  │   │ │   │
│  │  │  │  └─────────┘  └─────────┘  └─────────┘  │   │ │   │
│  │  │  │                                           │   │ │   │
│  │  │  │  ┌─────────┐  ┌─────────┐  ┌─────────┐  │   │ │   │
│  │  │  │  │ Search  │  │Bookmark │  │  Feed   │  │   │ │   │
│  │  │  │  │ Service │  │ Service │  │ Service │  │   │ │   │
│  │  │  │  └─────────┘  └─────────┘  └─────────┘  │   │ │   │
│  │  │  │                                           │   │ │   │
│  │  │  │  ┌─────────────────────────────────┐     │   │ │   │
│  │  │  │  │      Celery Workers             │     │   │ │   │
│  │  │  │  │  - Content Processing           │     │   │ │   │
│  │  │  │  │  - AI Inference                 │     │   │ │   │
│  │  │  │  │  - Video Generation             │     │   │ │   │
│  │  │  │  └─────────────────────────────────┘     │   │ │   │
│  │  │  │                                           │   │ │   │
│  │  │  └──────────────────────────────────────────┘   │ │   │
│  │  │                                                  │   │
│  │  └─────────────────────────────────────────────────┘   │
│  │                                                       │
│  └───────────────────────────────────────────────────────┘
│                                                          │
│  ┌─────────────────┐    ┌─────────────────┐             │
│  │   RDS PostgreSQL│    │ ElastiCache     │             │
│  │   (Multi-AZ)    │    │ Redis Cluster   │             │
│  └─────────────────┘    └─────────────────┘             │
│                                                          │
│  ┌─────────────────┐    ┌─────────────────┐             │
│  │  MSK (Kafka)    │    │ OpenSearch      │             │
│  │  Cluster        │    │ (Elasticsearch) │             │
│  └─────────────────┘    └─────────────────┘             │
│                                                          │
│  ┌─────────────────┐                                     │
│  │   S3 Buckets    │                                     │
│  │   (Media Store) │                                     │
│  └─────────────────┘                                     │
│                                                          │
└─────────────────────────────────────────────────────────────┘
```

### 3.3 CI/CD Pipeline

```yaml
# GitHub Actions Workflow

name: Deploy to Production

on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run tests
        run: pytest --cov=app
      - name: Upload coverage
        uses: codecov/codecov-action@v3

  build:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Build Docker image
        run: docker build -t lawshots-backend:${{ github.sha }} .
      - name: Push to ECR
        run: |
          aws ecr get-login-password | docker login --username AWS --password-stdin $ECR_REGISTRY
          docker tag lawshots-backend:${{ github.sha }} $ECR_REGISTRY/lawshots-backend:latest
          docker push $ECR_REGISTRY/lawshots-backend:latest

  deploy:
    needs: build
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Configure kubectl
        uses: azure/k8s-set-context@v3
        with:
          kubeconfig: ${{ secrets.KUBE_CONFIG }}
      - name: Deploy to Kubernetes
        run: |
          kubectl set image deployment/backend backend=$ECR_REGISTRY/lawshots-backend:latest -n lawshots-production
          kubectl rollout status deployment/backend -n lawshots-production

  mobile-build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Flutter
        uses: subosito/flutter-action@v2
        with:
          flutter-version: '3.16.0'
      - name: Build APK
        run: |
          cd mobile
          flutter build apk --release
      - name: Upload APK
        uses: actions/upload-artifact@v3
        with:
          name: app-release
          path: mobile/build/app/outputs/flutter-apk/app-release.apk
```

---

## 4. Security Architecture

### 4.1 Authentication Flow

```
┌─────────┐     ┌─────────┐     ┌─────────┐     ┌─────────┐
│  Mobile │     │  Firebase│     │Backend  │     │PostgreSQL│
│   App   │     │   Auth  │     │  API    │     │   DB     │
└────┬────┘     └────┬────┘     └────┬────┘     └────┬────┘
     │               │               │               │
     │ 1. Register   │               │               │
     │──────────────>│               │               │
     │               │               │               │
     │ 2. Create User│               │               │
     │               │──────────────>│               │
     │               │               │               │
     │               │               │ 3. Store User │
     │               │               │──────────────>│
     │               │               │               │
     │ 4. ID Token   │               │               │
     │<──────────────│               │               │
     │               │               │               │
     │ 5. Login Request + Token      │               │
     │──────────────────────────────>│               │
     │               │               │               │
     │               │               │ 6. Verify Token│
     │               │<──────────────│               │
     │               │               │               │
     │               │               │ 7. Generate JWT│
     │               │               │──────────────>│
     │               │               │               │
     │ 8. Access Token + Refresh Token│               │
     │<──────────────────────────────│               │
     │               │               │               │
     │ 9. API Requests + Access Token│               │
     │──────────────────────────────>│               │
     │               │               │               │
```

### 4.2 Security Measures

| Layer | Measure | Implementation |
|-------|---------|----------------|
| Network | DDoS Protection | AWS Shield + CloudFront |
| Network | WAF | AWS WAF with OWASP ruleset |
| Network | TLS | TLS 1.3 everywhere |
| Application | Input Validation | Pydantic models |
| Application | SQL Injection | Parameterized queries (SQLAlchemy) |
| Application | XSS | Content-Security-Policy headers |
| Application | CSRF | CSRF tokens for state-changing ops |
| Authentication | MFA | TOTP for admin users |
| Authentication | Session Management | Short-lived JWTs + refresh tokens |
| Authorization | RBAC | Role-based access control |
| Data | Encryption at Rest | AES-256 (RDS, S3, EBS) |
| Data | Encryption in Transit | TLS 1.3 |
| Data | PII Protection | Field-level encryption |
| Monitoring | Audit Logs | All admin actions logged |
| Monitoring | Intrusion Detection | GuardDuty |
| Compliance | Data Residency | All data in India (Mumbai) |

---

## 5. Scalability Plan

### 5.1 Horizontal Scaling Strategy

| Component | Scaling Method | Trigger |
|-----------|---------------|---------|
| API Services | Kubernetes HPA | CPU > 70%, Memory > 80% |
| Celery Workers | KEDA (Event-driven) | Kafka queue depth |
| PostgreSQL | Read Replicas | Read/Write ratio > 5:1 |
| Redis | Cluster Mode | Memory > 75% |
| Elasticsearch | Add Data Nodes | Shard size > 50GB |
| S3 | Auto-scaling (inherent) | N/A |

### 5.2 Capacity Planning

| Metric | Current | Month 6 | Month 12 | Scaling Action |
|--------|---------|---------|----------|----------------|
| DAU | 1,000 | 10,000 | 50,000 | Add API pods |
| Articles/day | 50 | 100 | 200 | Add AI workers |
| API Calls/sec | 100 | 1,000 | 5,000 | Add ALB + pods |
| Storage (GB) | 100 | 500 | 2,000 | S3 lifecycle policies |
| Bandwidth (Mbps) | 100 | 500 | 2,000 | CDN + compression |

### 5.3 Database Sharding Strategy (Future)

```python
# When single PostgreSQL instance hits limits:

# Shard by user_id (hash-based)
shard_key = hash(user_id) % num_shards

# Shard mapping:
shard_0: user_id % 10 == 0
shard_1: user_id % 10 == 1
...
shard_9: user_id % 10 == 9

# Cross-shard queries handled by:
- Citus (PostgreSQL extension)
- Application-level aggregation
- Denormalization for common queries
```

---

## 6. Monitoring & Observability

### 6.1 Monitoring Stack

```
┌─────────────────────────────────────────────────────────┐
│                  Monitoring Architecture                 │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │  Prometheus  │  │   Grafana    │  │    Alertmanager│ │
│  │  (Metrics)   │  │  (Dashboards)│  │  (Alerts)    │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
│                                                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │    Jaeger    │  │   Loki       │  │  Sentry      │  │
│  │  (Tracing)   │  │   (Logs)     │  │  (Errors)    │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

### 6.2 Key Metrics to Monitor

**Application Metrics:**
- Request latency (p50, p95, p99)
- Error rate (4xx, 5xx)
- Throughput (requests/second)
- Active connections

**Business Metrics:**
- Daily Active Users (DAU)
- Articles published per day
- Average reading time
- Conversion rate (Free → Premium)

**Infrastructure Metrics:**
- CPU utilization
- Memory utilization
- Disk I/O
- Network throughput

**AI Pipeline Metrics:**
- Processing time per article
- Model inference latency
- Queue depth
- Success/failure rate

### 6.3 Alerting Rules

```yaml
# Alertmanager Configuration

groups:
  - name: critical
    rules:
      - alert: HighErrorRate
        expr: rate(http_requests_total{status=~"5.."}[5m]) > 0.05
        for: 5m
        labels:
          severity: critical
        annotations:
          summary: "High error rate detected"
      
      - alert: HighLatency
        expr: histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[5m])) > 0.5
        for: 10m
        labels:
          severity: warning
        annotations:
          summary: "High latency detected"
      
      - alert: DatabaseDown
        expr: pg_up == 0
        for: 1m
        labels:
          severity: critical
        annotations:
          summary: "PostgreSQL database is down"
      
      - alert: AIPipelineBacklog
        expr: kafka_consumer_group_lag > 1000
        for: 15m
        labels:
          severity: warning
        annotations:
          summary: "AI processing pipeline has backlog"
```

---

## 7. Disaster Recovery

### 7.1 Backup Strategy

| Component | Backup Method | Frequency | Retention |
|-----------|--------------|-----------|-----------|
| PostgreSQL | WAL Archiving + Base Backup | Continuous + Daily | 30 days |
| S3 | Cross-Region Replication | Real-time | Indefinite |
| Elasticsearch | Snapshot to S3 | Hourly | 7 days |
| Redis | RDB Snapshots | Every 5 minutes | 1 day |
| Kubernetes | Velero | Daily | 7 days |

### 7.2 Recovery Time Objectives (RTO/RPO)

| Component | RTO | RPO |
|-----------|-----|-----|
| API Services | 5 minutes | 0 (stateless) |
| PostgreSQL | 15 minutes | 5 minutes |
| Elasticsearch | 30 minutes | 1 hour |
| Redis | 10 minutes | 5 minutes |
| S3 | 0 (inherent durability) | 0 |

### 7.3 Failover Strategy

```python
# Multi-AZ Deployment:
- Primary: ap-south-1a
- Secondary: ap-south-1b
- Tertiary: ap-south-1c

# Database Failover:
- RDS Automatic Failover (< 2 minutes)
- Read replica promotion

# DNS Failover:
- Route53 Health Checks
- Failover routing policy

# Regional Disaster Recovery:
- Cold standby in ap-southeast-1 (Singapore)
- RPO: 24 hours
- RTO: 4 hours
```

---

## 8. Cost Optimization

### 8.1 Cost Allocation

| Service | Monthly Cost (Estimated) | Optimization Strategy |
|---------|-------------------------|----------------------|
| EKS | ₹40,000 | Spot instances for workers |
| RDS | ₹60,000 | Reserved instances, read replicas |
| ElastiCache | ₹30,000 | Appropriate node sizing |
| S3 | ₹20,000 | Lifecycle policies, Intelligent Tiering |
| Data Transfer | ₹50,000 | CloudFront CDN |
| AI/ML (GPU) | ₹1,00,000 | Spot instances, model optimization |
| Monitoring | ₹10,000 | Self-hosted vs managed |
| **Total** | **₹3,10,000/month** | |

### 8.2 Cost Reduction Tactics

1. **Spot Instances:** Use for stateless workloads (Celery workers, batch jobs)
2. **Reserved Instances:** Commit to 1-year RI for baseline capacity
3. **Auto-scaling:** Scale down during off-peak hours
4. **Caching:** Aggressive caching to reduce database load
5. **CDN:** CloudFront for static assets and media
6. **Model Optimization:** Quantization, distillation for AI models
7. **Storage Lifecycle:** Move old data to S3 Glacier

---

## 9. Technology Summary

| Layer | Technology | Justification |
|-------|------------|---------------|
| Mobile | Flutter | Cross-platform, fast development |
| Backend | FastAPI | High performance, async support |
| Database | PostgreSQL | ACID compliance, JSON support |
| Cache | Redis | Low latency, rich data structures |
| Search | Elasticsearch | Full-text search, analytics |
| Message Queue | Kafka | High throughput, event streaming |
| AI Models | Qwen/Llama | Open-source, cost-effective |
| Container Orchestration | Kubernetes | Scalability, reliability |
| CI/CD | GitHub Actions | Integration with GitHub |
| Monitoring | Prometheus + Grafana | Industry standard, flexible |
| Cloud | AWS | India presence, comprehensive services |

---

**Document Version:** 1.0  
**Last Updated:** January 2025  
**Prepared By:** LawShots India Architecture Team  
**Status:** Approved for Implementation
