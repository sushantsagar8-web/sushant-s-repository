# LawShots India

## AI-Powered Legal News Platform for India

LawShots India is a mobile-first application that transforms complex legal developments into simple, engaging, and accurate legal stories for ordinary Indian citizens.

### Features

- **Legal Shorts Feed**: Vertically scrollable feed of 60-word legal news summaries
- **AI Legal Simplifier**: Convert legal jargon into plain English/Hindi
- **Daily Digests**: Daily, weekly, and monthly legal current affairs
- **Legal Reels**: Auto-generated short video stories (30/60/90 seconds)
- **Personalized Feed**: ML-powered recommendations based on interests
- **Advanced Search**: Search by judge, case name, statute, court, topic
- **Bookmark System**: Save, organize, and export legal content
- **Push Notifications**: Real-time alerts for landmark judgments

### Tech Stack

**Backend:**
- FastAPI (Python 3.11+)
- PostgreSQL 15
- Redis (Cache & Message Queue)
- Elasticsearch (Search)
- Celery (Background Tasks)

**Mobile:**
- Flutter 3.x (Android & iOS)

**AI/ML:**
- Qwen/Llama (Summarization)
- IndicTrans2 (Translation)
- Custom Recommendation Engine

**Infrastructure:**
- Docker & Kubernetes
- AWS (Mumbai Region)
- Firebase (Auth & Push Notifications)

### Quick Start

#### Prerequisites
- Docker & Docker Compose
- Python 3.11+
- Flutter 3.x (for mobile development)

#### Backend Setup

```bash
cd backend

# Copy environment file
cp .env.example .env

# Start all services with Docker Compose
cd ../docker
docker-compose up -d

# Access API documentation
open http://localhost:8000/docs
```

#### Mobile Setup

```bash
cd mobile

# Install dependencies
flutter pub get

# Run on Android emulator
flutter run

# Build release APK
flutter build apk --release
```

### Project Structure

```
lawshots-india/
├── backend/                 # FastAPI Backend
│   ├── app/
│   │   ├── api/            # API endpoints
│   │   ├── core/           # Configuration & security
│   │   ├── db/             # Database migrations
│   │   ├── models/         # SQLAlchemy models
│   │   └── services/       # Business logic
│   ├── tests/              # Test suite
│   ├── requirements.txt    # Python dependencies
│   └── Dockerfile
├── mobile/                  # Flutter Mobile App
│   ├── lib/
│   │   ├── screens/        # App screens
│   │   ├── widgets/        # Reusable widgets
│   │   ├── models/         # Data models
│   │   ├── services/       # API services
│   │   └── providers/      # State management
│   └── pubspec.yaml
├── docker/                  # Docker configuration
│   └── docker-compose.yml
└── docs/                    # Documentation
    ├── PRD.md
    ├── SYSTEM_ARCHITECTURE.md
    └── DATABASE_SCHEMA.sql
```

### API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /api/v1/content/feed` | Get paginated content feed |
| `GET /api/v1/content/{id}` | Get article details |
| `GET /api/v1/search?q=` | Search articles |
| `POST /api/v1/auth/register` | Register new user |
| `POST /api/v1/auth/login` | Login user |
| `GET /api/v1/bookmarks` | Get user bookmarks |
| `GET /api/v1/notifications` | Get notifications |
| `GET /api/v1/feed/personalized` | Get personalized feed |

### Development

#### Running Tests

```bash
cd backend
pytest --cov=app
```

#### Code Formatting

```bash
# Backend
black app/
ruff check app/

# Mobile
dart format lib/
```

### Deployment

See [DEPLOYMENT.md](./DEPLOYMENT.md) for production deployment guide.

### Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

### License

Proprietary - All rights reserved

### Contact

- Website: https://lawshots.in
- Email: support@lawshots.in

---

**Built with ❤️ for Indian Legal Awareness**
