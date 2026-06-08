-- LawShots India Database Schema
-- PostgreSQL 15+
-- Version: 1.0

-- Enable required extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pg_trgm";
CREATE EXTENSION IF NOT EXISTS "citext";

-- ============================================================================
-- ENUM TYPES
-- ============================================================================

CREATE TYPE user_role AS ENUM ('user', 'premium_user', 'admin', 'super_admin');
CREATE TYPE subscription_status AS ENUM ('active', 'inactive', 'cancelled', 'expired');
CREATE TYPE subscription_plan AS ENUM ('free', 'monthly', 'annual', 'b2b');
CREATE TYPE article_status AS ENUM ('draft', 'pending_review', 'published', 'archived', 'rejected');
CREATE TYPE article_type AS ENUM ('judgment', 'order', 'news', 'legislative', 'analysis');
CREATE TYPE verification_status AS ENUM ('verified', 'unverified', 'disputed', 'developing');
CREATE TYPE notification_type AS ENUM ('breaking_news', 'digest', 'personalized', 'system');
CREATE TYPE notification_priority AS ENUM ('critical', 'high', 'medium', 'low');
CREATE TYPE language AS ENUM ('en', 'hi', 'ta', 'te', 'bn');
CREATE TYPE category AS ENUM (
    'supreme_court',
    'high_court',
    'constitutional',
    'criminal',
    'civil',
    'corporate',
    'taxation',
    'arbitration',
    'technology_law',
    'data_privacy',
    'environment',
    'international'
);

-- ============================================================================
-- USERS & AUTHENTICATION
-- ============================================================================

CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    firebase_uid VARCHAR(255) UNIQUE NOT NULL,
    email CITEXT UNIQUE NOT NULL,
    phone VARCHAR(20),
    password_hash VARCHAR(255),
    role user_role DEFAULT 'user',
    is_active BOOLEAN DEFAULT true,
    is_email_verified BOOLEAN DEFAULT false,
    is_phone_verified BOOLEAN DEFAULT false,
    last_login_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    deleted_at TIMESTAMP WITH TIME ZONE
);

CREATE INDEX idx_users_firebase_uid ON users(firebase_uid);
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_role ON users(role);

CREATE TABLE user_profiles (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID UNIQUE NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    full_name VARCHAR(255),
    avatar_url TEXT,
    date_of_birth DATE,
    gender VARCHAR(20),
    occupation VARCHAR(100),
    organization VARCHAR(255),
    city VARCHAR(100),
    state VARCHAR(100),
    country VARCHAR(100) DEFAULT 'India',
    bio TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_user_profiles_user_id ON user_profiles(user_id);

CREATE TABLE user_preferences (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID UNIQUE NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    preferred_language language DEFAULT 'en',
    secondary_language language,
    notifications_enabled BOOLEAN DEFAULT true,
    email_notifications BOOLEAN DEFAULT true,
    push_notifications BOOLEAN DEFAULT true,
    quiet_hours_start TIME DEFAULT '22:00',
    quiet_hours_end TIME DEFAULT '07:00',
    content_reading_level VARCHAR(20) DEFAULT 'student', -- citizen, student, professional
    auto_play_reels BOOLEAN DEFAULT true,
    data_saver_mode BOOLEAN DEFAULT false,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_user_preferences_user_id ON user_preferences(user_id);

CREATE TABLE user_interests (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    category category NOT NULL,
    subcategory VARCHAR(100),
    follow_score INTEGER DEFAULT 1,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(user_id, category, subcategory)
);

CREATE INDEX idx_user_interests_user_id ON user_interests(user_id);
CREATE INDEX idx_user_interests_category ON user_interests(category);

-- ============================================================================
-- SUBSCRIPTIONS & PAYMENTS
-- ============================================================================

CREATE TABLE subscription_plans_master (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    plan_name subscription_plan UNIQUE NOT NULL,
    display_name VARCHAR(100) NOT NULL,
    description TEXT,
    price_monthly NUMERIC(10, 2) DEFAULT 0,
    price_annual NUMERIC(10, 2) DEFAULT 0,
    currency VARCHAR(3) DEFAULT 'INR',
    features JSONB NOT NULL DEFAULT '{}',
    max_bookmarks INTEGER DEFAULT 100,
    max_folders INTEGER DEFAULT 5,
    daily_article_limit INTEGER,
    has_ads BOOLEAN DEFAULT true,
    has_offline_mode BOOLEAN DEFAULT false,
    has_exam_prep BOOLEAN DEFAULT false,
    is_active BOOLEAN DEFAULT true,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO subscription_plans_master (plan_name, display_name, price_monthly, price_annual, features, max_bookmarks, max_folders, daily_article_limit, has_ads, has_offline_mode, has_exam_prep) VALUES
('free', 'Free Tier', 0, 0, '{"basic_search": true, "standard_audio": true}', 100, 5, 20, true, false, false),
('monthly', 'Premium Monthly', 299, 0, '{"advanced_search": true, "premium_audio": true, "unlimited_bookmarks": true}', NULL, NULL, NULL, false, true, true),
('annual', 'Premium Annual', 0, 2999, '{"advanced_search": true, "premium_audio": true, "unlimited_bookmarks": true, "pdf_export": true}', NULL, NULL, NULL, false, true, true),
('b2b', 'Legal Research Pro', 9999, 0, '{"api_access": true, "bulk_export": true, "dedicated_support": true}', NULL, NULL, NULL, false, true, true);

CREATE TABLE user_subscriptions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    plan_id UUID NOT NULL REFERENCES subscription_plans_master(id),
    status subscription_status DEFAULT 'inactive',
    start_date TIMESTAMP WITH TIME ZONE NOT NULL,
    end_date TIMESTAMP WITH TIME ZONE,
    cancelled_at TIMESTAMP WITH TIME ZONE,
    cancellation_reason TEXT,
    auto_renew BOOLEAN DEFAULT true,
    trial_ends_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_user_subscriptions_user_id ON user_subscriptions(user_id);
CREATE INDEX idx_user_subscriptions_status ON user_subscriptions(status);
CREATE INDEX idx_user_subscriptions_end_date ON user_subscriptions(end_date);

CREATE TABLE payments (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    subscription_id UUID REFERENCES user_subscriptions(id) ON DELETE SET NULL,
    amount NUMERIC(10, 2) NOT NULL,
    currency VARCHAR(3) DEFAULT 'INR',
    payment_method VARCHAR(50), -- razorpay, stripe, google_pay, apple_pay
    payment_gateway_txn_id VARCHAR(255),
    status VARCHAR(50) DEFAULT 'pending', -- pending, success, failed, refunded
    failure_reason TEXT,
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_payments_user_id ON payments(user_id);
CREATE INDEX idx_payments_subscription_id ON payments(subscription_id);
CREATE INDEX idx_payments_status ON payments(status);

-- ============================================================================
-- SOURCES
-- ============================================================================

CREATE TABLE sources (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(255) NOT NULL,
    display_name VARCHAR(255) NOT NULL,
    url TEXT NOT NULL,
    logo_url TEXT,
    source_type VARCHAR(50) NOT NULL, -- official, news, educational, blog
    tier INTEGER NOT NULL DEFAULT 3, -- 1=highest priority, 5=lowest
    trust_score NUMERIC(3, 2) DEFAULT 0.5, -- 0.0 to 1.0
    is_active BOOLEAN DEFAULT true,
    auto_publish BOOLEAN DEFAULT false,
    rss_feed_url TEXT,
    api_endpoint TEXT,
    scrape_config JSONB DEFAULT '{}',
    rate_limit_per_hour INTEGER DEFAULT 60,
    last_scraped_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_sources_tier ON sources(tier);
CREATE INDEX idx_sources_active ON sources(is_active);

-- Insert default sources
INSERT INTO sources (name, display_name, url, source_type, tier, trust_score, auto_publish) VALUES
('supreme_court_india', 'Supreme Court of India', 'https://main.sci.gov.in', 'official', 1, 1.0, true),
('delhi_high_court', 'Delhi High Court', 'https://delhihighcourt.nic.in', 'official', 2, 0.95, true),
('pib', 'Press Information Bureau', 'https://pib.gov.in', 'official', 1, 0.98, true),
('livelaw', 'LiveLaw', 'https://www.livelaw.in', 'news', 3, 0.85, false),
('bar_and_bench', 'Bar and Bench', 'https://www.barandbench.com', 'news', 3, 0.85, false),
('the_hindu', 'The Hindu - Legal News', 'https://www.thehindu.com', 'news', 4, 0.80, false),
('indian_express', 'Indian Express - Legal', 'https://indianexpress.com', 'news', 4, 0.80, false);

-- ============================================================================
-- ARTICLES & CONTENT
-- ============================================================================

CREATE TABLE articles (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    title VARCHAR(500) NOT NULL,
    slug VARCHAR(500) UNIQUE NOT NULL,
    summary_30 VARCHAR(100),
    summary_60 VARCHAR(500) NOT NULL,
    summary_120 TEXT,
    full_content TEXT,
    original_text TEXT, -- Original source text before summarization
    article_type article_type NOT NULL DEFAULT 'news',
    status article_status DEFAULT 'pending_review',
    verification_status verification_status DEFAULT 'unverified',
    
    -- Categorization
    primary_category category NOT NULL,
    tags VARCHAR(100)[],
    
    -- Court/Authority details
    court_name VARCHAR(255),
    bench_strength INTEGER,
    judge_names VARCHAR(255)[],
    case_number VARCHAR(100),
    case_name VARCHAR(500),
    statutes_involved VARCHAR(255)[],
    
    -- Source attribution
    source_id UUID REFERENCES sources(id),
    source_url TEXT NOT NULL,
    source_published_at TIMESTAMP WITH TIME ZONE,
    
    -- Language
    language language DEFAULT 'en',
    translated_from UUID REFERENCES articles(id), -- For translations
    
    -- Media
    thumbnail_url TEXT,
    image_urls TEXT[],
    video_url TEXT, -- For reels
    audio_url TEXT, -- TTS narration
    
    -- Metadata
    view_count INTEGER DEFAULT 0,
    share_count INTEGER DEFAULT 0,
    bookmark_count INTEGER DEFAULT 0,
    average_read_time_seconds INTEGER,
    
    -- Publishing
    published_at TIMESTAMP WITH TIME ZONE,
    archived_at TIMESTAMP WITH TIME ZONE,
    
    -- AI Processing
    ai_model_used VARCHAR(100),
    processing_metadata JSONB DEFAULT '{}',
    
    -- Audit
    created_by UUID REFERENCES users(id),
    reviewed_by UUID REFERENCES users(id),
    approved_by UUID REFERENCES users(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    deleted_at TIMESTAMP WITH TIME ZONE
);

CREATE INDEX idx_articles_status ON articles(status);
CREATE INDEX idx_articles_category ON articles(primary_category);
CREATE INDEX idx_articles_published_at ON articles(published_at);
CREATE INDEX idx_articles_source ON articles(source_id);
CREATE INDEX idx_articles_language ON articles(language);
CREATE INDEX idx_articles_verification ON articles(verification_status);
CREATE INDEX idx_articles_slug ON articles(slug);
CREATE INDEX idx_articles_search_title ON articles USING gin(title gin_trgm_ops);
CREATE INDEX idx_articles_search_content ON articles USING gin(summary_120 gin_trgm_ops);
CREATE INDEX idx_articles_judge_names ON articles USING gin(judge_names);
CREATE INDEX idx_articles_statutes ON articles USING gin(statutes_involved);

CREATE TABLE article_versions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    article_id UUID NOT NULL REFERENCES articles(id) ON DELETE CASCADE,
    version_number INTEGER NOT NULL,
    title VARCHAR(500),
    summary_60 VARCHAR(500),
    summary_120 TEXT,
    changes_made TEXT,
    changed_by UUID REFERENCES users(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_article_versions_article_id ON article_versions(article_id);
CREATE INDEX idx_article_versions_version ON article_versions(version_number);

CREATE TABLE article_categories (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    article_id UUID NOT NULL REFERENCES articles(id) ON DELETE CASCADE,
    category category NOT NULL,
    confidence_score NUMERIC(3, 2), -- AI confidence in categorization
    is_primary BOOLEAN DEFAULT false,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(article_id, category)
);

CREATE INDEX idx_article_categories_article_id ON article_categories(article_id);
CREATE INDEX idx_article_categories_category ON article_categories(category);

CREATE TABLE article_interactions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    article_id UUID NOT NULL REFERENCES articles(id) ON DELETE CASCADE,
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    interaction_type VARCHAR(50) NOT NULL, -- view, like, share, bookmark, complete_read
    duration_seconds INTEGER, -- Time spent reading
    scroll_depth NUMERIC(5, 2), -- Percentage scrolled
    device_type VARCHAR(50), -- mobile, tablet, web
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(article_id, user_id, interaction_type, DATE(created_at))
);

CREATE INDEX idx_article_interactions_article_id ON article_interactions(article_id);
CREATE INDEX idx_article_interactions_user_id ON article_interactions(user_id);
CREATE INDEX idx_article_interactions_type ON article_interactions(interaction_type);
CREATE INDEX idx_article_interactions_created_at ON article_interactions(created_at);

-- ============================================================================
-- BOOKMARKS
-- ============================================================================

CREATE TABLE bookmark_folders (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    color VARCHAR(7), -- Hex color code
    icon VARCHAR(50),
    is_default BOOLEAN DEFAULT false,
    sort_order INTEGER DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(user_id, name)
);

CREATE INDEX idx_bookmark_folders_user_id ON bookmark_folders(user_id);

-- Create default folders for existing users (trigger would handle this in production)
INSERT INTO bookmark_folders (user_id, name, is_default, sort_order) 
SELECT id, 'Favorites', true, 1 FROM users WHERE NOT EXISTS (
    SELECT 1 FROM bookmark_folders WHERE user_id = users.id AND name = 'Favorites'
);

CREATE TABLE bookmarks (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    article_id UUID NOT NULL REFERENCES articles(id) ON DELETE CASCADE,
    folder_id UUID REFERENCES bookmark_folders(id) ON DELETE SET NULL,
    notes TEXT,
    tags VARCHAR(100)[],
    highlight_text TEXT,
    is_starred BOOLEAN DEFAULT false,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(user_id, article_id)
);

CREATE INDEX idx_bookmarks_user_id ON bookmarks(user_id);
CREATE INDEX idx_bookmarks_article_id ON bookmarks(article_id);
CREATE INDEX idx_bookmarks_folder_id ON bookmarks(folder_id);
CREATE INDEX idx_bookmarks_created_at ON bookmarks(created_at);

-- ============================================================================
-- NOTIFICATIONS
-- ============================================================================

CREATE TABLE notifications (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title VARCHAR(255) NOT NULL,
    body TEXT NOT NULL,
    notification_type notification_type NOT NULL,
    priority notification_priority DEFAULT 'medium',
    
    -- Deep linking
    action_type VARCHAR(50), -- open_article, open_category, open_settings
    action_data JSONB DEFAULT '{}', -- {article_id, category, etc.}
    
    -- Article reference
    article_id UUID REFERENCES articles(id) ON DELETE SET NULL,
    
    -- Delivery
    is_read BOOLEAN DEFAULT false,
    read_at TIMESTAMP WITH TIME ZONE,
    delivered_at TIMESTAMP WITH TIME ZONE,
    firebase_message_id VARCHAR(255),
    
    -- Scheduling
    scheduled_for TIMESTAMP WITH TIME ZONE,
    expires_at TIMESTAMP WITH TIME ZONE,
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_notifications_user_id ON notifications(user_id);
CREATE INDEX idx_notifications_is_read ON notifications(is_read);
CREATE INDEX idx_notifications_type ON notifications(notification_type);
CREATE INDEX idx_notifications_priority ON notifications(priority);
CREATE INDEX idx_notifications_created_at ON notifications(created_at);
CREATE INDEX idx_notifications_scheduled ON notifications(scheduled_for) WHERE scheduled_for IS NOT NULL;

CREATE TABLE notification_preferences (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID UNIQUE NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    breaking_news BOOLEAN DEFAULT true,
    supreme_court_updates BOOLEAN DEFAULT true,
    high_court_updates BOOLEAN DEFAULT true,
    constitutional_updates BOOLEAN DEFAULT true,
    criminal_law_updates BOOLEAN DEFAULT false,
    corporate_law_updates BOOLEAN DEFAULT false,
    daily_digest BOOLEAN DEFAULT true,
    weekly_digest BOOLEAN DEFAULT false,
    exam_alerts BOOLEAN DEFAULT false,
    marketing_communications BOOLEAN DEFAULT false,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_notification_preferences_user_id ON notification_preferences(user_id);

-- ============================================================================
-- ADMIN & MODERATION
-- ============================================================================

CREATE TABLE admin_users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID UNIQUE NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    permissions JSONB NOT NULL DEFAULT '{}',
    can_approve_content BOOLEAN DEFAULT false,
    can_publish_content BOOLEAN DEFAULT false,
    can_manage_users BOOLEAN DEFAULT false,
    can_view_analytics BOOLEAN DEFAULT false,
    can_send_notifications BOOLEAN DEFAULT false,
    can_manage_sources BOOLEAN DEFAULT false,
    last_activity_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_admin_users_user_id ON admin_users(user_id);

CREATE TABLE admin_actions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    admin_user_id UUID NOT NULL REFERENCES admin_users(id) ON DELETE CASCADE,
    action_type VARCHAR(100) NOT NULL, -- approve_article, reject_article, ban_user, send_notification
    entity_type VARCHAR(50), -- article, user, notification
    entity_id UUID,
    old_values JSONB,
    new_values JSONB,
    reason TEXT,
    ip_address INET,
    user_agent TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_admin_actions_admin_user_id ON admin_actions(admin_user_id);
CREATE INDEX idx_admin_actions_action_type ON admin_actions(action_type);
CREATE INDEX idx_admin_actions_entity ON admin_actions(entity_type, entity_id);
CREATE INDEX idx_admin_actions_created_at ON admin_actions(created_at);

CREATE TABLE content_review_queue (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    article_id UUID UNIQUE NOT NULL REFERENCES articles(id) ON DELETE CASCADE,
    assigned_to UUID REFERENCES admin_users(id),
    priority INTEGER DEFAULT 5, -- 1=highest, 10=lowest
    review_notes TEXT,
    rejection_reason TEXT,
    status VARCHAR(50) DEFAULT 'pending', -- pending, in_review, approved, rejected
    reviewed_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_content_review_queue_status ON content_review_queue(status);
CREATE INDEX idx_content_review_queue_assigned_to ON content_review_queue(assigned_to);
CREATE INDEX idx_content_review_queue_priority ON content_review_queue(priority);

-- ============================================================================
-- ANALYTICS
-- ============================================================================

CREATE TABLE analytics_events (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    event_name VARCHAR(100) NOT NULL,
    user_id UUID REFERENCES users(id) ON DELETE SET NULL,
    session_id VARCHAR(255),
    device_info JSONB DEFAULT '{}',
    app_version VARCHAR(20),
    os_version VARCHAR(20),
    properties JSONB DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_analytics_events_event_name ON analytics_events(event_name);
CREATE INDEX idx_analytics_events_user_id ON analytics_events(user_id);
CREATE INDEX idx_analytics_events_created_at ON analytics_events(created_at);
CREATE INDEX idx_analytics_events_session_id ON analytics_events(session_id);

CREATE TABLE content_metrics_daily (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    date DATE NOT NULL,
    article_id UUID REFERENCES articles(id) ON DELETE CASCADE,
    views INTEGER DEFAULT 0,
    unique_views INTEGER DEFAULT 0,
    shares INTEGER DEFAULT 0,
    bookmarks INTEGER DEFAULT 0,
    average_read_time_seconds INTEGER,
    completion_rate NUMERIC(5, 2), -- Percentage who read till end
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(date, article_id)
);

CREATE INDEX idx_content_metrics_daily_date ON content_metrics_daily(date);
CREATE INDEX idx_content_metrics_daily_article_id ON content_metrics_daily(article_id);

CREATE TABLE user_metrics_daily (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    date DATE NOT NULL,
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    sessions_count INTEGER DEFAULT 0,
    articles_read INTEGER DEFAULT 0,
    time_spent_minutes INTEGER DEFAULT 0,
    bookmarks_added INTEGER DEFAULT 0,
    shares_count INTEGER DEFAULT 0,
    is_active BOOLEAN DEFAULT false,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(date, user_id)
);

CREATE INDEX idx_user_metrics_daily_date ON user_metrics_daily(date);
CREATE INDEX idx_user_metrics_daily_user_id ON user_metrics_daily(user_id);

-- ============================================================================
-- SEARCH HISTORY & SAVED SEARCHES
-- ============================================================================

CREATE TABLE search_history (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    query_text VARCHAR(500) NOT NULL,
    filters_applied JSONB DEFAULT '{}',
    results_count INTEGER,
    clicked_article_ids UUID[],
    session_id VARCHAR(255),
    device_type VARCHAR(50),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_search_history_user_id ON search_history(user_id);
CREATE INDEX idx_search_history_query ON search_history USING gin(query_text gin_trgm_ops);
CREATE INDEX idx_search_history_created_at ON search_history(created_at);

CREATE TABLE saved_searches (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    name VARCHAR(100) NOT NULL,
    query_text VARCHAR(500) NOT NULL,
    filters JSONB DEFAULT '{}',
    notify_on_new_results BOOLEAN DEFAULT false,
    last_notified_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(user_id, name)
);

CREATE INDEX idx_saved_searches_user_id ON saved_searches(user_id);

-- ============================================================================
-- REELS (VIDEO CONTENT)
-- ============================================================================

CREATE TABLE reels (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    article_id UUID REFERENCES articles(id) ON DELETE SET NULL,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    video_url TEXT NOT NULL,
    thumbnail_url TEXT,
    duration_seconds INTEGER NOT NULL,
    reel_type VARCHAR(50) DEFAULT 'auto_generated', -- auto_generated, manual, curated
    video_format VARCHAR(20) DEFAULT 'vertical', -- vertical, square
    resolution VARCHAR(20) DEFAULT '1080x1920',
    
    -- Audio
    voice_type VARCHAR(50), -- male, female, specific_voice
    language language DEFAULT 'en',
    subtitles_url TEXT,
    background_music_url TEXT,
    
    -- Script
    script_text TEXT,
    script_versions JSONB DEFAULT '[]',
    
    -- Engagement
    view_count INTEGER DEFAULT 0,
    like_count INTEGER DEFAULT 0,
    share_count INTEGER DEFAULT 0,
    average_watch_time_seconds INTEGER,
    completion_rate NUMERIC(5, 2),
    
    -- Status
    status article_status DEFAULT 'pending_review',
    published_at TIMESTAMP WITH TIME ZONE,
    
    -- Processing
    processing_status VARCHAR(50) DEFAULT 'pending', -- pending, processing, completed, failed
    processing_error TEXT,
    ai_model_used VARCHAR(100),
    
    created_by UUID REFERENCES users(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_reels_status ON reels(status);
CREATE INDEX idx_reels_published_at ON reels(published_at);
CREATE INDEX idx_reels_article_id ON reels(article_id);

-- ============================================================================
-- API KEYS (For B2B)
-- ============================================================================

CREATE TABLE api_keys (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    name VARCHAR(100) NOT NULL,
    key_hash VARCHAR(255) NOT NULL UNIQUE,
    prefix VARCHAR(10) NOT NULL, -- First 10 chars for identification
    permissions JSONB DEFAULT '{}',
    rate_limit_per_minute INTEGER DEFAULT 60,
    rate_limit_per_day INTEGER DEFAULT 10000,
    is_active BOOLEAN DEFAULT true,
    expires_at TIMESTAMP WITH TIME ZONE,
    last_used_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_api_keys_user_id ON api_keys(user_id);
CREATE INDEX idx_api_keys_key_hash ON api_keys(key_hash);
CREATE INDEX idx_api_keys_active ON api_keys(is_active);

-- ============================================================================
-- DEVICE TOKENS (For Push Notifications)
-- ============================================================================

CREATE TABLE device_tokens (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    token VARCHAR(500) NOT NULL,
    platform VARCHAR(20) NOT NULL, -- android, ios, web
    app_version VARCHAR(20),
    is_active BOOLEAN DEFAULT true,
    last_used_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(user_id, token)
);

CREATE INDEX idx_device_tokens_user_id ON device_tokens(user_id);
CREATE INDEX idx_device_tokens_token ON device_tokens(token);
CREATE INDEX idx_device_tokens_platform ON device_tokens(platform);

-- ============================================================================
-- AUDIT LOG (General Purpose)
-- ============================================================================

CREATE TABLE audit_log (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    table_name VARCHAR(100) NOT NULL,
    record_id UUID NOT NULL,
    action VARCHAR(20) NOT NULL, -- INSERT, UPDATE, DELETE
    old_values JSONB,
    new_values JSONB,
    changed_by UUID REFERENCES users(id),
    changed_by_ip INET,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_audit_log_table_name ON audit_log(table_name);
CREATE INDEX idx_audit_log_record_id ON audit_log(record_id);
CREATE INDEX idx_audit_log_created_at ON audit_log(created_at);

-- ============================================================================
-- FUNCTIONS & TRIGGERS
-- ============================================================================

-- Function to update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Apply updated_at trigger to relevant tables
CREATE TRIGGER update_users_updated_at BEFORE UPDATE ON users
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_user_profiles_updated_at BEFORE UPDATE ON user_profiles
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_user_preferences_updated_at BEFORE UPDATE ON user_preferences
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_subscription_plans_updated_at BEFORE UPDATE ON subscription_plans_master
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_user_subscriptions_updated_at BEFORE UPDATE ON user_subscriptions
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_sources_updated_at BEFORE UPDATE ON sources
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_articles_updated_at BEFORE UPDATE ON articles
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_bookmark_folders_updated_at BEFORE UPDATE ON bookmark_folders
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_notification_preferences_updated_at BEFORE UPDATE ON notification_preferences
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_admin_users_updated_at BEFORE UPDATE ON admin_users
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_content_review_queue_updated_at BEFORE UPDATE ON content_review_queue
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Function to create slug from title
CREATE OR REPLACE FUNCTION create_slug(title VARCHAR)
RETURNS VARCHAR AS $$
DECLARE
    slug_text VARCHAR;
BEGIN
    slug_text := lower(regexp_replace(title, '[^a-zA-Z0-9\s-]', '', 'g'));
    slug_text := regexp_replace(slug_text, '\s+', '-', 'g');
    slug_text := regexp_replace(slug_text, '-+', '-', 'g');
    slug_text := trim(both '-' from slug_text);
    RETURN slug_text || '-' || substr(md5(random()::text), 1, 8);
END;
$$ LANGUAGE plpgsql;

-- Function to increment view count
CREATE OR REPLACE FUNCTION increment_article_view(article_uuid UUID)
RETURNS void AS $$
BEGIN
    UPDATE articles 
    SET view_count = view_count + 1 
    WHERE id = article_uuid;
END;
$$ LANGUAGE plpgsql;

-- Function to get article with author info
CREATE OR REPLACE FUNCTION get_article_with_details(article_uuid UUID)
RETURNS TABLE (
    id UUID,
    title VARCHAR,
    summary_60 VARCHAR,
    primary_category category,
    court_name VARCHAR,
    source_name VARCHAR,
    published_at TIMESTAMP WITH TIME ZONE,
    view_count BIGINT
) AS $$
BEGIN
    RETURN QUERY
    SELECT 
        a.id,
        a.title,
        a.summary_60,
        a.primary_category,
        a.court_name,
        s.display_name as source_name,
        a.published_at,
        a.view_count
    FROM articles a
    LEFT JOIN sources s ON a.source_id = s.id
    WHERE a.id = article_uuid AND a.status = 'published';
END;
$$ LANGUAGE plpgsql;

-- ============================================================================
-- VIEWS
-- ============================================================================

-- View for active premium users
CREATE VIEW active_premium_users AS
SELECT 
    u.id,
    u.email,
    u.full_name,
    sp.plan_name,
    us.start_date,
    us.end_date,
    us.status
FROM users u
JOIN user_subscriptions us ON u.id = us.user_id
JOIN subscription_plans_master sp ON us.plan_id = sp.id
WHERE us.status = 'active' 
    AND (us.end_date IS NULL OR us.end_date > CURRENT_TIMESTAMP)
    AND sp.plan_name != 'free';

-- View for trending articles (last 24 hours)
CREATE VIEW trending_articles AS
SELECT 
    a.id,
    a.title,
    a.primary_category,
    a.view_count,
    a.share_count,
    a.bookmark_count,
    a.published_at,
    (a.view_count * 1 + a.share_count * 5 + a.bookmark_count * 3) as trend_score
FROM articles a
WHERE a.status = 'published'
    AND a.published_at >= CURRENT_TIMESTAMP - INTERVAL '24 hours'
ORDER BY trend_score DESC
LIMIT 50;

-- View for daily stats
CREATE VIEW daily_stats AS
SELECT 
    CURRENT_DATE as date,
    (SELECT COUNT(*) FROM users WHERE DATE(created_at) = CURRENT_DATE) as new_users,
    (SELECT COUNT(*) FROM users WHERE last_login_at >= CURRENT_TIMESTAMP - INTERVAL '24 hours') as active_users,
    (SELECT COUNT(*) FROM articles WHERE DATE(published_at) = CURRENT_DATE AND status = 'published') as articles_published,
    (SELECT SUM(views) FROM content_metrics_daily WHERE date = CURRENT_DATE) as total_views,
    (SELECT COUNT(*) FROM user_subscriptions WHERE status = 'active' AND DATE(updated_at) = CURRENT_DATE) as new_subscriptions;

-- ============================================================================
-- SEED DATA
-- ============================================================================

-- Insert default categories for user interests
INSERT INTO user_interests (user_id, category) 
SELECT 
    (SELECT id FROM users LIMIT 1),
    unnest(ARRAY[
        'supreme_court',
        'high_court',
        'constitutional',
        'criminal',
        'civil',
        'corporate',
        'taxation',
        'arbitration',
        'technology_law',
        'data_privacy',
        'environment',
        'international'
    ])
WHERE NOT EXISTS (SELECT 1 FROM user_interests);

-- ============================================================================
-- COMMENTS
-- ============================================================================

COMMENT ON TABLE users IS 'Core user authentication and account information';
COMMENT ON TABLE user_profiles IS 'Extended user profile information';
COMMENT ON TABLE user_preferences IS 'User app preferences and settings';
COMMENT ON TABLE articles IS 'Main content table for legal news and summaries';
COMMENT ON TABLE sources IS 'Content sources with trust scores and scraping config';
COMMENT ON TABLE bookmarks IS 'User saved articles with notes and folders';
COMMENT ON TABLE notifications IS 'Push notification queue and history';
COMMENT ON TABLE admin_users IS 'Admin user permissions and capabilities';
COMMENT ON TABLE content_review_queue IS 'Articles pending editorial review';
COMMENT ON TABLE analytics_events IS 'Raw analytics event tracking';
COMMENT ON TABLE reels IS 'Short-form video content generated from articles';

-- ============================================================================
-- END OF SCHEMA
-- ============================================================================
