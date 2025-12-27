-- Database Schema for PhishSim
-- PostgreSQL Database Schema
-- Run this file first to create all tables before importing seed data

-- Drop existing tables if they exist (optional - uncomment if needed)
-- DROP TABLE IF EXISTS user_logs CASCADE;
-- DROP TABLE IF EXISTS simulation_results CASCADE;
-- DROP TABLE IF EXISTS user_analytics CASCADE;
-- DROP TABLE IF EXISTS training_sessions CASCADE;
-- DROP TABLE IF EXISTS phishing_events CASCADE;
-- DROP TABLE IF EXISTS campaigns CASCADE;
-- DROP TABLE IF EXISTS phishing_scenarios CASCADE;
-- DROP TABLE IF EXISTS users CASCADE;

-- =====================================================
-- 1. USERS TABLE
-- =====================================================
CREATE TABLE IF NOT EXISTS users (
    user_id VARCHAR(50) PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(255) NOT NULL,
    organization VARCHAR(255),
    role VARCHAR(50) DEFAULT 'general',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_active TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create index on email for faster lookups
CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
CREATE INDEX IF NOT EXISTS idx_users_organization ON users(organization);

-- =====================================================
-- 2. PHISHING_SCENARIOS TABLE
-- =====================================================
CREATE TABLE IF NOT EXISTS phishing_scenarios (
    scenario_id VARCHAR(50) PRIMARY KEY,
    scenario_type VARCHAR(50) NOT NULL,
    email_subject TEXT,
    email_body TEXT,
    sender_email VARCHAR(255),
    indicators TEXT,
    difficulty_level VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create index on scenario_type and difficulty_level
CREATE INDEX IF NOT EXISTS idx_scenarios_type ON phishing_scenarios(scenario_type);
CREATE INDEX IF NOT EXISTS idx_scenarios_difficulty ON phishing_scenarios(difficulty_level);

-- =====================================================
-- 3. CAMPAIGNS TABLE
-- =====================================================
CREATE TABLE IF NOT EXISTS campaigns (
    campaign_id VARCHAR(50) PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    template_name VARCHAR(100),
    difficulty VARCHAR(20),
    email_subject TEXT,
    email_body TEXT,
    sender_email VARCHAR(255),
    sender_name VARCHAR(255),
    phishing_type VARCHAR(50),
    target_indicators TEXT,
    tracking_token VARCHAR(255),
    tracking_link TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for campaigns
CREATE INDEX IF NOT EXISTS idx_campaigns_template ON campaigns(template_name);
CREATE INDEX IF NOT EXISTS idx_campaigns_difficulty ON campaigns(difficulty);
CREATE INDEX IF NOT EXISTS idx_campaigns_tracking_token ON campaigns(tracking_token);

-- =====================================================
-- 4. PHISHING_EVENTS TABLE
-- =====================================================
CREATE TABLE IF NOT EXISTS phishing_events (
    event_id SERIAL PRIMARY KEY,
    user_id VARCHAR(50) NOT NULL,
    campaign_id VARCHAR(50) NOT NULL,
    event_type VARCHAR(50) NOT NULL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ip_address VARCHAR(50),
    user_agent TEXT,
    session_id VARCHAR(100),
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (campaign_id) REFERENCES campaigns(campaign_id) ON DELETE CASCADE
);

-- Create indexes for phishing_events
CREATE INDEX IF NOT EXISTS idx_events_user ON phishing_events(user_id);
CREATE INDEX IF NOT EXISTS idx_events_campaign ON phishing_events(campaign_id);
CREATE INDEX IF NOT EXISTS idx_events_type ON phishing_events(event_type);
CREATE INDEX IF NOT EXISTS idx_events_session ON phishing_events(session_id);
CREATE INDEX IF NOT EXISTS idx_events_timestamp ON phishing_events(timestamp);

-- =====================================================
-- 5. TRAINING_SESSIONS TABLE
-- =====================================================
CREATE TABLE IF NOT EXISTS training_sessions (
    session_id VARCHAR(100) PRIMARY KEY,
    user_id VARCHAR(50) NOT NULL,
    campaign_id VARCHAR(50) NOT NULL,
    started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    completed_at TIMESTAMP,
    messages TEXT,
    awareness_score INTEGER,
    rag_sources TEXT,
    questions_asked INTEGER DEFAULT 0,
    time_spent_seconds INTEGER DEFAULT 0,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (campaign_id) REFERENCES campaigns(campaign_id) ON DELETE CASCADE
);

-- Create indexes for training_sessions
CREATE INDEX IF NOT EXISTS idx_training_user ON training_sessions(user_id);
CREATE INDEX IF NOT EXISTS idx_training_campaign ON training_sessions(campaign_id);
CREATE INDEX IF NOT EXISTS idx_training_started ON training_sessions(started_at);
CREATE INDEX IF NOT EXISTS idx_training_completed ON training_sessions(completed_at);

-- =====================================================
-- 6. USER_ANALYTICS TABLE
-- =====================================================
CREATE TABLE IF NOT EXISTS user_analytics (
    user_id VARCHAR(50) PRIMARY KEY,
    total_campaigns INTEGER DEFAULT 0,
    clicks INTEGER DEFAULT 0,
    credential_entries INTEGER DEFAULT 0,
    reports INTEGER DEFAULT 0,
    average_score REAL DEFAULT 0,
    last_trained_at TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Create indexes for user_analytics
CREATE INDEX IF NOT EXISTS idx_analytics_avg_score ON user_analytics(average_score);
CREATE INDEX IF NOT EXISTS idx_analytics_last_trained ON user_analytics(last_trained_at);

-- =====================================================
-- 7. SIMULATION_RESULTS TABLE
-- =====================================================
CREATE TABLE IF NOT EXISTS simulation_results (
    result_id SERIAL PRIMARY KEY,
    user_id VARCHAR(50) NOT NULL,
    scenario_id VARCHAR(50) NOT NULL,
    is_phishing_identified BOOLEAN,
    identified_indicators TEXT,
    time_taken_seconds INTEGER,
    confidence_level INTEGER,
    score INTEGER,
    feedback TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (scenario_id) REFERENCES phishing_scenarios(scenario_id) ON DELETE CASCADE
);

-- Create indexes for simulation_results
CREATE INDEX IF NOT EXISTS idx_results_user ON simulation_results(user_id);
CREATE INDEX IF NOT EXISTS idx_results_scenario ON simulation_results(scenario_id);
CREATE INDEX IF NOT EXISTS idx_results_score ON simulation_results(score);
CREATE INDEX IF NOT EXISTS idx_results_created ON simulation_results(created_at);

-- =====================================================
-- 8. USER_LOGS TABLE
-- =====================================================
CREATE TABLE IF NOT EXISTS user_logs (
    log_id SERIAL PRIMARY KEY,
    user_id VARCHAR(50) NOT NULL,
    action_type VARCHAR(50),
    action_data TEXT,
    ip_address VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Create indexes for user_logs
CREATE INDEX IF NOT EXISTS idx_logs_user ON user_logs(user_id);
CREATE INDEX IF NOT EXISTS idx_logs_action_type ON user_logs(action_type);
CREATE INDEX IF NOT EXISTS idx_logs_created ON user_logs(created_at);

-- =====================================================
-- COMMENTS ON TABLES
-- =====================================================
COMMENT ON TABLE users IS 'Stores user account information';
COMMENT ON TABLE phishing_scenarios IS 'Stores phishing email templates and scenarios';
COMMENT ON TABLE campaigns IS 'Stores active phishing simulation campaigns';
COMMENT ON TABLE phishing_events IS 'Tracks user interactions with phishing campaigns';
COMMENT ON TABLE training_sessions IS 'Stores RAG-powered training session data';
COMMENT ON TABLE user_analytics IS 'Aggregated user performance metrics';
COMMENT ON TABLE simulation_results IS 'Individual simulation attempt results';
COMMENT ON TABLE user_logs IS 'Audit log of all user actions';

-- =====================================================
-- VERIFICATION QUERIES
-- =====================================================
-- Run these to verify the schema was created correctly

-- List all tables
-- SELECT table_name FROM information_schema.tables WHERE table_schema = 'public' ORDER BY table_name;

-- Check table structure
-- \d users
-- \d phishing_scenarios
-- \d campaigns
-- \d phishing_events
-- \d training_sessions
-- \d user_analytics
-- \d simulation_results
-- \d user_logs

-- Count tables
-- SELECT
--     schemaname,
--     tablename,
--     tableowner
-- FROM pg_tables
-- WHERE schemaname = 'public'
-- ORDER BY tablename;

-- Show all foreign keys
-- SELECT
--     tc.table_name,
--     kcu.column_name,
--     ccu.table_name AS foreign_table_name,
--     ccu.column_name AS foreign_column_name
-- FROM
--     information_schema.table_constraints AS tc
--     JOIN information_schema.key_column_usage AS kcu
--       ON tc.constraint_name = kcu.constraint_name
--     JOIN information_schema.constraint_column_usage AS ccu
--       ON ccu.constraint_name = tc.constraint_name
-- WHERE constraint_type = 'FOREIGN KEY'
-- ORDER BY tc.table_name;
