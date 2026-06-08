# LawShots India - Complete Project Documentation

## 📋 Table of Contents

1. [Project Overview](#project-overview)
2. [Current Progress](#current-progress)
3. [Architecture](#architecture)
4. [Getting Started](#getting-started)
5. [Development Guide](#development-guide)
6. [Deployment](#deployment)

---

## 🎯 Project Overview

**LawShots India** is an AI-powered mobile application that transforms complex legal information into simple, engaging, and accurate short-form content for Indian citizens.

### Vision
Make legal information accessible to every Indian citizen through technology and AI.

### Target Audience
- General citizens seeking legal awareness
- UPSC & Judiciary aspirants
- Law students
- Young lawyers
- Legal professionals

---

## ✅ Current Progress

### Completed Components

#### 1. Backend (FastAPI)
- ✅ FastAPI application structure
- ✅ Database models (SQLAlchemy)
- ✅ Authentication endpoints
- ✅ Content management API
- ✅ Search functionality
- ✅ Bookmark system
- ✅ Notification management
- ✅ Admin endpoints
- ✅ Docker configuration
- ✅ Environment setup

**Location:** `/workspace/lawshots-india/backend/`

#### 2. Mobile App (Flutter)
- ✅ Project structure with Clean Architecture
- ✅ Theme system (colors, typography)
- ✅ Constants and configuration
- ✅ Domain entities (User, Article, Notification)
- ✅ API client with token refresh
- ✅ Repository pattern
- ✅ Router configuration
- ✅ Legal Short Card widget
- ✅ Main app scaffold

**Location:** `/workspace/lawshots-india/mobile/`

#### 3. AI Pipeline
- ✅ Content processing pipeline
- ✅ Summarization processor
- ✅ Classification processor
- ✅ Translation processor (English-Hindi)
- ✅ Keyword extraction
- ✅ Content validation
- ✅ Landmark/Breaking detection

**Location:** `/workspace/lawshots-india/ai_pipeline/`

#### 4. Web Scrapers
- ✅ Supreme Court scraper
- ✅ LiveLaw scraper (RSS)
- ✅ Bar and Bench scraper (RSS)
- ✅ PIB scraper
- ✅ The Hindu legal news scraper
- ✅ Content deduplication
- ✅ Async collection system

**Location:** `/workspace/lawshots-india/scrapers/`

#### 5. Documentation
- ✅ Product Requirements Document (PRD)
- ✅ System Architecture
- ✅ Database Schema
- ✅ API Specifications

**Location:** `/workspace/lawshots-india/docs/`

---

## 🏗️ Architecture

### System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        Client Layer                          │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   Flutter   │  │    Admin    │  │     API     │         │
│  │    Mobile   │  │    Panel    │  │   Clients   │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                      API Gateway (Nginx)                     │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    Application Layer                         │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────────────────────────────────────────────┐    │
│  │              FastAPI Backend Service                 │    │
│  ├─────────────────────────────────────────────────────┤    │
│  │  Auth │ Content │ Search │ Bookmarks │ Notifications │   │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                            │
            ┌───────────────┼───────────────┐
            ▼               ▼               ▼
┌─────────────────┐ ┌─────────────┐ ┌─────────────────┐
│   PostgreSQL    │ │   Redis     │ │  Elasticsearch  │
│   (Primary DB)  │ │   (Cache)   │ │    (Search)     │
└─────────────────┘ └─────────────┘ └─────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                     AI/ML Layer                              │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │Summarization│  │Translation  │  │Classification│         │
│  │   (Qwen)    │  │  (IndicTrans)│  │  (Custom)   │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                   Content Collection                         │
├─────────────────────────────────────────────────────────────┤
│  Supreme Court │ High Courts │ Legal News │ Government     │
└─────────────────────────────────────────────────────────────┘
```

### Tech Stack

| Component | Technology |
|-----------|------------|
| Mobile App | Flutter (Dart) |
| Backend API | FastAPI (Python) |
| Database | PostgreSQL 15 |
| Cache | Redis 7 |
| Search | Elasticsearch 8 |
| AI Models | Qwen, Llama, IndicTrans |
| Container | Docker, Kubernetes |
| CI/CD | GitHub Actions |
| Cloud | AWS/GCP |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- Flutter 3.16+
- Docker & Docker Compose
- Node.js 18+ (for admin panel)
- PostgreSQL 15
- Redis 7

### Backend Setup

```bash
cd /workspace/lawshots-india/backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env

# Update .env with your credentials

# Run migrations
alembic upgrade head

# Start the server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Mobile App Setup

```bash
cd /workspace/lawshots-india/mobile

# Get Flutter dependencies
flutter pub get

# Generate freezed files
flutter pub run build_runner build --delete-conflicting-outputs

# Run on Android emulator
flutter run

# Run on iOS simulator
flutter run -d ios
```

### AI Pipeline Setup

```bash
cd /workspace/lawshots-india/ai_pipeline

# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Test the pipeline
python content_processor.py
```

### Scraper Setup

```bash
cd /workspace/lawshots-india/scrapers

# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install aiohttp beautifulsoup4 lxml feedparser

# Test collection
python content_collector.py
```

### Docker Deployment

```bash
cd /workspace/lawshots-india/docker

# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

---

## 📁 Project Structure

```
/workspace/lawshots-india/
├── backend/                    # FastAPI Backend
│   ├── app/
│   │   ├── api/v1/endpoints/   # API routes
│   │   ├── core/               # Config, security
│   │   ├── db/                 # Database setup
│   │   ├── models/             # SQLAlchemy models
│   │   └── services/           # Business logic
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── mobile/                     # Flutter App
│   ├── lib/
│   │   ├── core/               # Theme, constants
│   │   ├── data/               # Data sources
│   │   ├── domain/             # Entities, repos
│   │   ├── presentation/       # UI, widgets
│   │   └── main.dart
│   ├── pubspec.yaml
│   └── test/
│
├── ai_pipeline/                # AI Processing
│   ├── content_processor.py
│   ├── models/
│   └── processors/
│
├── scrapers/                   # Web Scrapers
│   ├── content_collector.py
│   └── sources/
│
├── admin_panel/                # Admin Dashboard
│   └── (To be implemented)
│
├── docker/                     # Docker Config
│   └── docker-compose.yml
│
└── docs/                       # Documentation
    ├── PRD.md
    ├── SYSTEM_ARCHITECTURE.md
    ├── DATABASE_SCHEMA.sql
    └── README.md
```

---

## 🔧 Development Guide

### Backend API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/auth/register` | User registration |
| POST | `/api/v1/auth/login` | User login |
| GET | `/api/v1/content/articles` | Get articles feed |
| GET | `/api/v1/content/articles/{id}` | Get article details |
| GET | `/api/v1/search` | Search content |
| POST | `/api/v1/bookmarks` | Add bookmark |
| GET | `/api/v1/bookmarks` | Get bookmarks |
| GET | `/api/v1/notifications` | Get notifications |

### Mobile App Navigation

```dart
// Navigate to article detail
context.push('/article/${article.id}');

// Navigate to search
context.push('/search');

// Navigate to bookmarks
context.push('/bookmarks');
```

### AI Pipeline Usage

```python
from ai_pipeline.content_processor import ContentPipeline

pipeline = ContentPipeline()

result = await pipeline.process_content(
    raw_content=text,
    metadata={
        "id": "unique-id",
        "source": "Source Name",
        "source_url": "https://...",
    }
)
```

---

## 📊 Database Schema

Key tables implemented:
- `users` - User accounts
- `articles` - Legal content
- `bookmarks` - Saved articles
- `bookmark_folders` - Bookmark organization
- `notifications` - Push notifications
- `categories` - Content categories
- `subscriptions` - Premium subscriptions
- `payments` - Payment records

Full schema: `/workspace/lawshots-india/docs/DATABASE_SCHEMA.sql`

---

## 🎨 Design System

### Colors

- **Primary Blue:** `#1E3A8A`
- **Primary Gold:** `#D97706`
- **Success:** `#10B981`
- **Error:** `#EF4444`

### Typography

- **Font Family:** Poppins
- **Sizes:** 10px - 32px
- **Weights:** Regular, Medium, SemiBold, Bold

---

## 📱 Key Features

### 1. Legal Shorts Feed
- Vertical scrollable cards
- 60-word summaries
- Category tags
- Source attribution
- Audio narration

### 2. AI Simplification
- Legal jargon → Plain English
- Multiple summary lengths
- Hindi translation

### 3. Personalization
- Interest-based feed
- Category following
- Smart recommendations

### 4. Search
- Full-text search
- Filters (court, category, date)
- Advanced search options

### 5. Bookmarks
- Save articles
- Create folders
- Add notes
- Export

---

## 🔒 Security

- JWT authentication
- Token refresh mechanism
- Encrypted storage
- HTTPS enforcement
- Input validation
- Rate limiting
- CORS protection

---

## 📈 Monetization

### Free Tier
- 10 articles/day
- Basic categories
- Standard support

### Premium (₹299/month)
- Unlimited articles
- All categories
- Hindi translation
- Offline reading
- Priority support

### Exam Prep (₹999/month)
- Everything in Premium
- Quiz mode
- Previous year questions
- Study materials
- Performance tracking

---

## 🚀 Next Steps

### Immediate Tasks
1. Complete remaining Flutter screens
2. Implement Firebase integration
3. Build admin panel
4. Set up CI/CD pipeline
5. Create Play Store assets

### Short-term (2-4 weeks)
1. Integrate payment gateway
2. Implement video generation
3. Add push notifications
4. Beta testing

### Long-term (1-3 months)
1. Scale infrastructure
2. Add more content sources
3. Improve AI models
4. Launch marketing campaign

---

## 📞 Contact

- **Email:** support@lawshots.in
- **Website:** https://lawshots.in
- **GitHub:** /workspace/lawshots-india

---

## 📄 License

Proprietary - All rights reserved

---

*Last Updated: January 2024*
*Version: 1.0.0*
