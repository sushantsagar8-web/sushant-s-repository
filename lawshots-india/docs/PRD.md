# LawShots India - Product Requirements Document (PRD)

## 1. Executive Summary

**Product Name:** LawShots India  
**Vision:** Make legal information accessible to ordinary Indian citizens through short, engaging, and accurate legal stories.  
**Mission:** Transform complex legal developments into simple, digestible content for students, citizens, UPSC aspirants, judiciary aspirants, and young lawyers.

### 1.1 Problem Statement
- Legal information in India is complex, scattered, and inaccessible to common citizens
- Legal jargon creates barriers to understanding rights and obligations
- No dedicated platform exists for short-form legal current affairs
- Students and aspirants struggle to keep up with daily legal developments

### 1.2 Solution
A mobile-first application delivering:
- 60-word legal news summaries
- AI-powered legal simplification
- Daily/Weekly/Monthly digests
- Short video stories (Legal Reels)
- Personalized feeds based on user interests
- Multi-language support (English + Hindi)

---

## 2. Target Audience

| Segment | Description | Needs |
|---------|-------------|-------|
| Students | Law students, college students | Quick updates, exam prep |
| Citizens | General public | Understanding rights, legal awareness |
| UPSC Aspirants | Civil services candidates | Current affairs, constitutional law |
| Judiciary Aspirants | Judicial exam candidates | Case laws, judgments, legal updates |
| Young Lawyers | Practicing lawyers (0-5 years) | Stay updated, research aid |
| Legal Professionals | Senior lawyers, law firms | Client communication, marketing |

---

## 3. Core Features

### 3.1 Legal Shorts Feed
**Description:** Vertically scrollable feed of legal news cards

**Card Components:**
- Headline (max 80 characters)
- 60-word summary
- Source attribution (logo + name)
- Date & time
- Court/Authority name
- Category tag (color-coded)
- Read More button (expands to full article)
- Share button (WhatsApp, Twitter, LinkedIn)
- Save/Bookmark button
- Audio narration toggle (TTS)

**Technical Requirements:**
- Infinite scroll with pagination (20 items per page)
- Pre-fetching for smooth scrolling
- Offline caching of last 50 articles
- Image optimization (WebP format)

---

### 3.2 AI Legal Simplifier
**Description:** Convert complex legal text into plain language

**Input Sources:**
- Supreme Court Judgments
- High Court Orders
- Legislative Bills
- Gazette Notifications
- Law Commission Reports

**Output Levels:**
1. **Citizen Level** (Class 8 reading level)
2. **Student Level** (Class 12 reading level)
3. **Professional Level** (Law graduate level)

**Features:**
- Jargon glossary (tap to define)
- Key takeaways bullet points
- Related cases cross-reference
- Historical context timeline

---

### 3.3 Daily Legal Current Affairs
**Description:** Curated digests delivered at scheduled times

**Digest Types:**
| Type | Delivery Time | Content Count | Format |
|------|---------------|---------------|--------|
| Daily Digest | 7:00 AM IST | 15-20 stories | Text + Audio |
| Weekly Digest | Sunday 8:00 AM | 50-60 stories | PDF + Video |
| Monthly Digest | 1st of month | 200+ stories | Interactive Report |

**Categories:**
1. Supreme Court
2. High Courts (state-wise)
3. Constitutional Law
4. Criminal Law (IPC, CrPC, Evidence Act)
5. Civil Law (CPC, Contract Act)
6. Corporate Law (Companies Act, SEBI)
7. Taxation (Income Tax, GST)
8. Arbitration & Conciliation
9. Technology Law (IT Act, DPDP)
10. Data Privacy
11. Environment Law
12. International Law & Treaties

---

### 3.4 Legal Reels
**Description:** Auto-generated short video stories

**Video Formats:**
- 30 seconds (Quick updates)
- 60 seconds (Standard stories)
- 90 seconds (Deep dives)

**Components:**
- AI voice narration (male/female options)
- Auto-generated subtitles
- Animated legal infographics
- Court building icons
- Timeline graphics
- Background music (royalty-free)
- Branding watermark

**Generation Pipeline:**
1. Select top story of the day
2. Generate script (30/60/90 sec versions)
3. TTS voiceover generation
4. Subtitle synchronization
5. Visual asset compilation
6. Video rendering (MP4, H.264)
7. CDN distribution

---

### 3.5 Personalized Feed
**Description:** ML-powered recommendation engine

**User Preferences:**
Users can follow topics:
- Constitution & Fundamental Rights
- Criminal Law & Procedure
- Corporate & Commercial Law
- Judiciary Exams Prep
- Supreme Court Updates
- Specific State High Courts
- Legal Tech & Innovation
- Human Rights
- Women & Law
- Cyber Law

**Recommendation Signals:**
- Explicit follows
- Reading history
- Time spent per article
- Share behavior
- Search queries
- Bookmark patterns

**Algorithm:**
- Collaborative filtering
- Content-based filtering
- Hybrid approach
- A/B testing framework

---

### 3.6 Search Engine
**Description:** Elasticsearch-powered semantic search

**Search Fields:**
- Judge Name
- Case Name/Title
- Statute/Act Name
- Court Name
- Legal Topic
- Date Range
- Petitioner/Respondent
- Advocate Names
- Bench Strength

**Features:**
- Auto-complete suggestions
- Fuzzy matching
- Synonym expansion
- Filter by date, court, category
- Sort by relevance/date/popularity
- Search history
- Saved searches

---

### 3.7 Bookmark System
**Description:** Personal library for saved content

**Features:**
- Save stories to bookmarks
- Create custom folders (e.g., "Constitution Bench", "GST Updates")
- Add personal notes to bookmarks
- Tag bookmarks
- Export bookmarks as PDF
- Download summaries for offline
- Sync across devices

**Storage Limits:**
- Free Tier: 100 bookmarks, 5 folders
- Premium: Unlimited bookmarks, unlimited folders

---

### 3.8 Push Notifications
**Description:** Real-time alerts for important legal developments

**Notification Types:**
| Type | Priority | Example |
|------|----------|---------|
| Landmark Judgment | Critical | "SC decodes Article 370" |
| Constitution Bench | High | "5-judge bench hears Ayodhya review" |
| New Law Passed | High | "Parliament passes DPDP Bill" |
| Important HC Decision | Medium | "Delhi HC rules on bail guidelines" |
| Daily Digest Ready | Low | "Your daily legal update is ready" |
| Exam Alert | Medium | "Judiciary exam notification released" |

**Settings:**
- Per-category notification toggles
- Quiet hours (10 PM - 7 AM)
- Digest frequency selection
- Breaking news override

---

## 4. AI Content Pipeline

### 4.1 Workflow Architecture

```
┌─────────────────┐
│   Step 1:       │
│   Collection    │
│   (Web Scrapers │
│    + RSS + API) │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Step 2:       │
│   Deduplication │
│   (Fingerprint  │
│    + Semantic)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Step 3:       │
│   Validation    │
│   (Source Trust │
│    Score)       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Step 4:       │
│   Summarization │
│   (30/60/120    │
│    word versions│
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Step 5:       │
│   Classification│
│   (Keywords,    │
│    Hashtags,    │
│    Categories)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Step 6:       │
│   Translation   │
│   (EN ↔ HI)     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Step 7:       │
│   Storage       │
│   (PostgreSQL + │
│    Elasticsearch│
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Step 8:       │
│   Publishing    │
│   (Auto + Manual│
│    Review Queue)│
└─────────────────┘
```

### 4.2 Source Priority Matrix

| Tier | Sources | Priority | Auto-Publish |
|------|---------|----------|--------------|
| Tier 1 | Supreme Court, e-Courts, PIB, Gazette | Highest | Yes (after validation) |
| Tier 2 | High Courts, Ministry of Law | High | Yes |
| Tier 3 | LiveLaw, Bar & Bench, SCC Online | Medium | Semi-auto (review queue) |
| Tier 4 | News portals (Hindu, Express, etc.) | Medium | Review required |
| Tier 5 | Blogs, Opinion pieces | Low | Manual only |

---

## 5. Content Quality Rules

### 5.1 Accuracy Standards
- **NEVER** invent legal facts or case details
- **ALWAYS** cite original source with URL
- **PRESERVE** legal accuracy over readability
- **CLEARLY** distinguish:
  - Court observations (obiter dicta)
  - Interim orders
  - Final judgments
  - News reports vs. primary sources

### 5.2 Verification Flags
| Flag | Meaning | Action |
|------|---------|--------|
| ✅ Verified | Primary source confirmed | Auto-publish |
| ⚠️ Unverified | Secondary source only | Review queue |
| ❌ Disputed | Conflicting reports | Hold for manual review |
| 🔄 Developing | Story still evolving | Update continuously |

### 5.3 Attribution Requirements
Every article must display:
- Original source name
- Source logo/icon
- Publication date
- Direct link to source
- Last updated timestamp

---

## 6. Monetization Strategy

### 6.1 Revenue Streams

#### 6.1.1 Freemium Subscription Model
| Feature | Free Tier | Premium (₹299/month) | Premium Annual (₹2999/year) |
|---------|-----------|---------------------|----------------------------|
| Daily Articles | 20/day | Unlimited | Unlimited |
| Bookmarks | 100 | Unlimited | Unlimited |
| Folders | 5 | Unlimited | Unlimited |
| Audio Narration | Standard | Premium Voices | Premium Voices |
| Legal Reels | 10/day | Unlimited | Unlimited |
| Digests | Daily only | Daily + Weekly + Monthly | All + PDF exports |
| Search | Basic | Advanced filters | Advanced + Export |
| Ads | Yes | No | No |
| Offline Mode | Limited | Full | Full |
| Exam Prep Content | Sample | Full Access | Full Access |

#### 6.1.2 Legal Exam Preparation
- Judiciary exam question banks
- Previous year papers with solutions
- Mock tests
- Video lectures (partner content)
- Study material downloads
- Revenue share with content creators

#### 6.1.3 Sponsored Legal Education
- Law firms can sponsor educational content
- Clearly marked as "Sponsored"
- Topics: Legal tutorials, career guidance, practice areas
- CPM/CPC pricing model

#### 6.1.4 Law Firm Advertisements
- Banner ads in free tier
- Native advertising (sponsored articles)
- Lead generation for law firms
- Geo-targeted ads

#### 6.1.5 Legal Research Subscription (B2B)
- For law firms, corporates, libraries
- Advanced search features
- Bulk export capabilities
- API access
- Custom integrations
- Pricing: ₹9999/month per seat

### 6.2 Projected Revenue (Year 1)
| Stream | Month 6 | Month 12 |
|--------|---------|----------|
| Premium Subscriptions | ₹5L | ₹25L |
| Exam Prep | ₹2L | ₹10L |
| Sponsored Content | ₹1L | ₹8L |
| Advertisements | ₹1.5L | ₹12L |
| B2B Research | ₹0 | ₹5L |
| **Total MRR** | **₹9.5L** | **₹60L** |

---

## 7. Success Metrics (KPIs)

### 7.1 User Metrics
- DAU/MAU ratio > 40%
- Average session duration > 5 minutes
- Articles read per session > 8
- Retention D1 > 50%, D7 > 30%, D30 > 15%
- Conversion rate (Free → Premium) > 5%

### 7.2 Content Metrics
- Articles published per day: 50-100
- Average summarization accuracy: > 95%
- Time from source publication to app: < 30 minutes
- User-reported errors: < 1%

### 7.3 Technical Metrics
- App crash rate: < 0.5%
- API latency p95: < 200ms
- Uptime: > 99.9%
- Content pipeline success rate: > 98%

---

## 8. Compliance & Legal Considerations

### 8.1 Data Privacy
- Compliant with India's Digital Personal Data Protection (DPDP) Act, 2023
- User consent management
- Data localization (servers in India)
- Right to erasure implementation
- Privacy-by-design architecture

### 8.2 Copyright
- Fair use doctrine for news summarization
- Proper attribution to all sources
- No reproduction of full articles without license
- Original transformative content creation

### 8.3 Content Liability
- Disclaimer: "Summaries are for informational purposes only"
- Not legal advice disclaimer
- User agreement terms
- Takedown policy for disputed content

---

## 9. Go-to-Market Strategy

### 9.1 Launch Phases
**Phase 1 (Beta - Month 1-2)**
- Invite-only beta
- 500 users (law students, young lawyers)
- Core features only
- Feedback collection

**Phase 2 (Soft Launch - Month 3)**
- Android app on Play Store
- Open registration
- Delhi NCR focus
- College partnerships

**Phase 3 (National Launch - Month 4-6)**
- Pan-India marketing
- Influencer partnerships
- UPSC/Judiciary coaching tie-ups
- PR campaign

**Phase 4 (Scale - Month 7-12)**
- iOS launch
- Regional languages (Tamil, Telugu, Bengali)
- B2B product launch
- Series A fundraising

### 9.2 User Acquisition Channels
- College campus ambassadors
- Legal influencer partnerships
- YouTube legal channels
- LinkedIn thought leadership
- SEO content marketing
- Referral program (give 1 month free)
- Paid ads (Google, Instagram, Facebook)

---

## 10. Risk Assessment

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| Copyright lawsuits | Medium | High | Legal review, fair use policy, licensing |
| AI hallucinations | Medium | High | Human review layer, source verification |
| Low user retention | High | High | Gamification, push notifications, quality content |
| Server downtime | Low | High | Multi-AZ deployment, auto-scaling, monitoring |
| Regulatory changes | Medium | Medium | Legal compliance team, agile adaptation |
| Competition entry | High | Medium | First-mover advantage, network effects, brand |

---

## 11. Roadmap

### Q1 (Months 1-3)
- [x] MVP development
- [ ] Beta launch
- [ ] Core content pipeline
- [ ] 1000 beta users

### Q2 (Months 4-6)
- [ ] Public launch
- [ ] Premium subscriptions
- [ ] Legal Reels feature
- [ ] 10,000 MAU

### Q3 (Months 7-9)
- [ ] iOS app
- [ ] Hindi language support
- [ ] Exam prep content
- [ ] 50,000 MAU

### Q4 (Months 10-12)
- [ ] Regional languages
- [ ] B2B product
- [ ] Advanced AI features
- [ ] 200,000 MAU
- [ ] Series A raise

---

## 12. Team Structure (Initial)

| Role | Count | Responsibilities |
|------|-------|------------------|
| Backend Engineers | 2 | API, database, content pipeline |
| Mobile Developers | 2 | Android/iOS apps |
| AI/ML Engineer | 1 | Summarization, recommendations |
| DevOps Engineer | 1 | Infrastructure, CI/CD |
| UI/UX Designer | 1 | App design, admin panel |
| Legal Editor | 2 | Content review, quality control |
| Product Manager | 1 | Roadmap, stakeholder management |
| Growth Marketer | 1 | User acquisition, partnerships |

---

## 13. Budget Estimate (Year 1)

| Category | Monthly Cost | Annual Cost |
|----------|--------------|-------------|
| Cloud Infrastructure | ₹1,50,000 | ₹18,00,000 |
| AI/ML APIs | ₹1,00,000 | ₹12,00,000 |
| Third-party Services | ₹50,000 | ₹6,00,000 |
| Salaries (10 people) | ₹15,00,000 | ₹1,80,00,000 |
| Marketing | ₹3,00,000 | ₹36,00,000 |
| Legal & Compliance | ₹1,00,000 | ₹12,00,000 |
| Office & Operations | ₹2,00,000 | ₹24,00,000 |
| **Total** | **₹24,00,000** | **₹2,88,00,000** |

---

## 14. Appendix

### 14.1 Glossary
- **SC:** Supreme Court
- **HC:** High Court
- **DB:** Division Bench
- **FB:** Full Bench
- **CB:** Constitution Bench
- **SLP:** Special Leave Petition
- **W.P.:** Writ Petition
- **Cr.P.C.:** Code of Criminal Procedure
- **C.P.C.:** Code of Civil Procedure

### 14.2 Approved Source List
(See separate document: `sources.md`)

### 14.3 API Rate Limits
(See separate document: `api-specifications.md`)

---

**Document Version:** 1.0  
**Last Updated:** January 2025  
**Prepared By:** LawShots India Product Team  
**Status:** Approved for Development
