"""
Database Module - PostgreSQL Integration
Handles all database operations for user logs and analytics
"""

import psycopg2
from psycopg2.extras import RealDictCursor
from typing import List, Dict, Any, Optional
import os
from datetime import datetime, timedelta
import json

class Database:
    """PostgreSQL Database Handler"""
    
    def __init__(self):
        self.connection_params = {
            "host": os.getenv("DB_HOST", "localhost"),
            "port": os.getenv("DB_PORT", "5432"),
            "database": os.getenv("DB_NAME", "phishsim_db"),
            "user": os.getenv("DB_USER", "postgres"),
            "password": os.getenv("DB_PASSWORD", "password")
        }
        self.conn = None
        self.db_type = 'postgres'  # Default to postgres
    
    def initialize(self):
        """Initialize database connection and create tables"""
        try:
            self.conn = psycopg2.connect(**self.connection_params)
            self.db_type = 'postgres'
            self.create_tables()
            print("Database initialized successfully (PostgreSQL)")
        except Exception as e:
            print(f"Database initialization error: {e}")
            # Use SQLite as fallback
            self._initialize_sqlite_fallback()
    
    def _initialize_sqlite_fallback(self):
        """Use SQLite as fallback if PostgreSQL is not available"""
        import sqlite3
        self.conn = sqlite3.connect('phishsim.db', check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.db_type = 'sqlite'
        self.create_tables()
        print("Using SQLite fallback database")
    
    def _execute(self, cursor, query: str, params: tuple = None):
        """Execute query handling DB differences"""
        if self.db_type == 'postgres':
            # Convert ? to %s for Postgres
            query = query.replace('?', '%s')
        
        # Ensure params is a tuple/list
        if params is not None and not isinstance(params, (list, tuple)):
            params = (params,)
            
        return cursor.execute(query, params)

    def create_tables(self):
        """Create necessary database tables"""
        # Select correct auto-increment syntax
        auto_inc = "SERIAL" if self.db_type == 'postgres' else "INTEGER PRIMARY KEY AUTOINCREMENT"
        
        # For Postgres, SERIAL implies PRIMARY KEY. For SQLite we need the full string.
        # But wait, SERIAL PRIMARY KEY is valid in Postgres.
        # INTEGER PRIMARY KEY AUTOINCREMENT is valid in SQLite.
        
        # Let's use specific definitions map
        pk_def = "SERIAL PRIMARY KEY" if self.db_type == 'postgres' else "INTEGER PRIMARY KEY AUTOINCREMENT"
        
        tables = [
            """
            CREATE TABLE IF NOT EXISTS users (
                user_id VARCHAR(50) PRIMARY KEY,
                email VARCHAR(255) UNIQUE NOT NULL,
                name VARCHAR(255) NOT NULL,
                organization VARCHAR(255),
                role VARCHAR(50) DEFAULT 'general',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_active TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS phishing_scenarios (
                scenario_id VARCHAR(50) PRIMARY KEY,
                scenario_type VARCHAR(50) NOT NULL,
                email_subject TEXT,
                email_body TEXT,
                sender_email VARCHAR(255),
                indicators TEXT,
                difficulty_level VARCHAR(20),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """,
            """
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
            )
            """,
            f"""
            CREATE TABLE IF NOT EXISTS phishing_events (
                event_id {pk_def},
                user_id VARCHAR(50) NOT NULL,
                campaign_id VARCHAR(50) NOT NULL,
                event_type VARCHAR(50) NOT NULL,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                ip_address VARCHAR(50),
                user_agent TEXT,
                session_id VARCHAR(100)
            )
            """,
            """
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
                time_spent_seconds INTEGER DEFAULT 0
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS user_analytics (
                user_id VARCHAR(50) PRIMARY KEY,
                total_campaigns INTEGER DEFAULT 0,
                clicks INTEGER DEFAULT 0,
                credential_entries INTEGER DEFAULT 0,
                reports INTEGER DEFAULT 0,
                average_score REAL DEFAULT 0,
                last_trained_at TIMESTAMP
            )
            """,
            f"""
            CREATE TABLE IF NOT EXISTS simulation_results (
                result_id {pk_def},
                user_id VARCHAR(50) NOT NULL,
                scenario_id VARCHAR(50) NOT NULL,
                is_phishing_identified BOOLEAN,
                identified_indicators TEXT,
                time_taken_seconds INTEGER,
                confidence_level INTEGER,
                score INTEGER,
                feedback TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """,
            f"""
            CREATE TABLE IF NOT EXISTS user_logs (
                log_id {pk_def},
                user_id VARCHAR(50) NOT NULL,
                action_type VARCHAR(50),
                action_data TEXT,
                ip_address VARCHAR(50),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        ]
        
        cursor = self.conn.cursor()
        for table_sql in tables:
            try:
                # self._execute(cursor, table_sql) # DDL doesn't need placeholder swap usually
                self._execute(cursor, table_sql)
            except Exception as e:
                print(f"Error creating table: {e}")
        
        self.conn.commit()
        cursor.close()
    
    def create_user(self, user_id: str, email: str, name: str, organization: Optional[str] = None):
        """Create a new user"""
        cursor = self.conn.cursor()
        try:
            self._execute(cursor, 
                """
                INSERT INTO users (user_id, email, name, organization)
                VALUES (?, ?, ?, ?)
                """,
                (user_id, email, name, organization)
            )
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            raise e
        finally:
            cursor.close()

    def get_user(self, user_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve user by ID"""
        cursor = self.conn.cursor()
        try:
            self._execute(cursor, 
                "SELECT * FROM users WHERE user_id = ?",
                (user_id,)
            )
            row = cursor.fetchone()
            if row:
                columns = [desc[0] for desc in cursor.description]
                return dict(zip(columns, row))
            return None
        finally:
            cursor.close()
    
    def create_scenario(self, scenario_data: Dict[str, Any]):
        """Store a phishing scenario"""
        cursor = self.conn.cursor()
        try:
            self._execute(cursor, 
                """
                INSERT INTO phishing_scenarios
                (scenario_id, scenario_type, email_subject, email_body,
                 sender_email, indicators, difficulty_level)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    scenario_data['scenario_id'],
                    scenario_data['scenario_type'],
                    scenario_data.get('email_subject', ''),
                    scenario_data.get('email_body', ''),
                    scenario_data.get('sender_email', ''),
                    json.dumps(scenario_data.get('indicators', [])),
                    scenario_data.get('difficulty_level', 'medium')
                )
            )
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            print(f"Error creating scenario: {e}")
        finally:
            cursor.close()

    def get_scenario(self, scenario_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve scenario by ID"""
        cursor = self.conn.cursor()
        try:
            # Ensure scenario_id is a string and pass as list validation
            sid = str(scenario_id)
            self._execute(cursor, 
                "SELECT * FROM phishing_scenarios WHERE scenario_id = ?",
                [sid]
            )
            row = cursor.fetchone()
            if row:
                columns = [desc[0] for desc in cursor.description]
                scenario = dict(zip(columns, row))
                scenario['indicators'] = json.loads(scenario.get('indicators', '[]'))
                return scenario
            return None
        finally:
            cursor.close()
    
    def log_simulation_result(
        self,
        user_id: str,
        scenario_id: str,
        score: int,
        feedback: Dict[str, Any],
        response_data: Dict[str, Any]
    ):
        """Log simulation result"""
        cursor = self.conn.cursor()
        try:
            self._execute(cursor, 
                """
                INSERT INTO simulation_results
                (user_id, scenario_id, is_phishing_identified,
                 identified_indicators, time_taken_seconds,
                 confidence_level, score, feedback)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    user_id,
                    scenario_id,
                    response_data.get('is_phishing_identified', False),
                    json.dumps(response_data.get('identified_indicators', [])),
                    response_data.get('time_taken_seconds', 0),
                    response_data.get('confidence_level', 0),
                    score,
                    json.dumps(feedback)
                )
            )
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            print(f"Error logging result: {e}")
        finally:
            cursor.close()
    
    def get_user_statistics(self, user_id: str) -> Dict[str, Any]:
        """Get user performance statistics"""
        cursor = self.conn.cursor()
        try:
            # Total simulations
            self._execute(cursor, 
                "SELECT COUNT(*) as total FROM simulation_results WHERE user_id = ?",
                (user_id,)
            )
            row = cursor.fetchone()
            total = row[0] if row else 0

            # Average score
            self._execute(cursor, 
                "SELECT AVG(score) as avg_score FROM simulation_results WHERE user_id = ?",
                (user_id,)
            )
            row = cursor.fetchone()
            avg_score = row[0] if row and row[0] else 0

            # Success rate
            self._execute(cursor, 
                """
                SELECT
                    COUNT(*) as correct
                FROM simulation_results
                WHERE user_id = ? AND is_phishing_identified = TRUE
                """,
                (user_id,)
            )
            row = cursor.fetchone()
            correct = row[0] if row else 0
            success_rate = (correct / total * 100) if total > 0 else 0

            # Recent performance
            self._execute(cursor, 
                """
                SELECT score, created_at
                FROM simulation_results
                WHERE user_id = ?
                ORDER BY created_at DESC
                LIMIT 10
                """,
                (user_id,)
            )
            rows = cursor.fetchall()
            columns = [desc[0] for desc in cursor.description]
            recent_scores = [dict(zip(columns, row)) for row in rows]

            return {
                "total_simulations": total,
                "average_score": round(avg_score, 2),
                "success_rate": round(success_rate, 2),
                "recent_scores": recent_scores
            }
        finally:
            cursor.close()
    
    def get_user_feedback_history(self, user_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Get user's feedback history"""
        cursor = self.conn.cursor()
        try:
            self._execute(cursor, 
                """
                SELECT
                    sr.result_id,
                    sr.scenario_id,
                    ps.scenario_type,
                    sr.score,
                    sr.feedback,
                    sr.created_at
                FROM simulation_results sr
                JOIN phishing_scenarios ps ON sr.scenario_id = ps.scenario_id
                WHERE sr.user_id = ?
                ORDER BY sr.created_at DESC
                LIMIT ?
                """,
                (user_id, limit)
            )
            rows = cursor.fetchall()
            columns = [desc[0] for desc in cursor.description]

            history = []
            for row in rows:
                item = dict(zip(columns, row))
                item['feedback'] = json.loads(item['feedback']) if item['feedback'] else {}
                history.append(item)

            return history
        finally:
            cursor.close()
    
    def get_analytics_trends(self, user_id: Optional[str] = None, days: int = 30) -> Dict[str, Any]:
        """Get analytics trends"""
        cursor = self.conn.cursor()
        try:
            start_date = datetime.now() - timedelta(days=days)

            # Build query based on user_id
            if user_id:
                user_filter = "WHERE user_id = ? AND created_at >= ?"
                params = (user_id, start_date)
            else:
                user_filter = "WHERE created_at >= ?"
                params = (start_date,)

            # Average score over time
            self._execute(cursor, 
                f"""
                SELECT
                    DATE(created_at) as date,
                    AVG(score) as avg_score,
                    COUNT(*) as count
                FROM simulation_results
                {user_filter}
                GROUP BY DATE(created_at)
                ORDER BY date
                """,
                params
            )
            rows = cursor.fetchall()
            columns = [desc[0] for desc in cursor.description]
            daily_trends = [dict(zip(columns, row)) for row in rows]

            # Performance by difficulty
            self._execute(cursor, 
                f"""
                SELECT
                    ps.difficulty_level,
                    AVG(sr.score) as avg_score,
                    COUNT(*) as count
                FROM simulation_results sr
                JOIN phishing_scenarios ps ON sr.scenario_id = ps.scenario_id
                {user_filter}
                GROUP BY ps.difficulty_level
                """,
                params
            )
            rows = cursor.fetchall()
            columns = [desc[0] for desc in cursor.description]
            difficulty_stats = [dict(zip(columns, row)) for row in rows]

            return {
                "daily_trends": daily_trends,
                "difficulty_stats": difficulty_stats,
                "period_days": days
            }
        finally:
            cursor.close()
    
    def log_action(self, user_id: str, action_type: str, action_data: Dict[str, Any], ip_address: str = ""):
        """Log user action"""
        cursor = self.conn.cursor()
        try:
            self._execute(cursor, 
                """
                INSERT INTO user_logs (user_id, action_type, action_data, ip_address)
                VALUES (?, ?, ?, ?)
                """,
                (user_id, action_type, json.dumps(action_data), ip_address)
            )
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            print(f"Error logging action: {e}")
        finally:
            cursor.close()
    
    def check_connection(self) -> str:
        """Check database connection status"""
        try:
            cursor = self.conn.cursor()
            self._execute(cursor, "SELECT 1")
            cursor.close()
            return "healthy"
        except Exception:
            return "unhealthy"
    
    # NEW METHODS FOR CAMPAIGNS
    def create_campaign(self, campaign_data: Dict[str, Any]):
        """Create a new phishing campaign"""
        cursor = self.conn.cursor()
        try:
            self._execute(cursor, 
                """
                INSERT INTO campaigns 
                (campaign_id, name, template_name, difficulty, email_subject, 
                 email_body, sender_email, sender_name, phishing_type, 
                 target_indicators, tracking_token, tracking_link)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    campaign_data['campaign_id'],
                    campaign_data['name'],
                    campaign_data.get('template_name', ''),
                    campaign_data.get('difficulty', 'medium'),
                    campaign_data['email_subject'],
                    campaign_data['email_body'],
                    campaign_data['sender_email'],
                    campaign_data.get('sender_name', ''),
                    campaign_data.get('phishing_type', ''),
                    json.dumps(campaign_data.get('indicators', [])),
                    campaign_data.get('tracking_token', ''),
                    campaign_data.get('tracking_link', '')
                )
            )
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            print(f"Error creating campaign: {e}")
        finally:
            cursor.close()
    
    def get_campaign(self, campaign_id: str) -> Optional[Dict[str, Any]]:
        """Get campaign by ID"""
        cursor = self.conn.cursor()
        try:
            self._execute(cursor, "SELECT * FROM campaigns WHERE campaign_id = ?", (campaign_id,))
            row = cursor.fetchone()
            if row:
                columns = [desc[0] for desc in cursor.description]
                campaign = dict(zip(columns, row))
                campaign['indicators'] = json.loads(campaign.get('target_indicators', '[]'))
                return campaign
            return None
        finally:
            cursor.close()
    
    def list_campaigns(self, limit: int = 50) -> List[Dict[str, Any]]:
        """List all campaigns"""
        cursor = self.conn.cursor()
        try:
            self._execute(cursor, "SELECT * FROM campaigns ORDER BY created_at DESC LIMIT ?", (limit,))
            rows = cursor.fetchall()
            columns = [desc[0] for desc in cursor.description]
            return [dict(zip(columns, row)) for row in rows]
        finally:
            cursor.close()
    
    # NEW METHODS FOR PHISHING EVENTS
    def log_phishing_event(self, event_data: Dict[str, Any]):
        """Log a phishing event"""
        cursor = self.conn.cursor()
        try:
            self._execute(cursor, 
                """
                INSERT INTO phishing_events 
                (user_id, campaign_id, event_type, ip_address, user_agent, session_id)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    event_data['user_id'],
                    event_data['campaign_id'],
                    event_data['event_type'],
                    event_data.get('ip_address', ''),
                    event_data.get('user_agent', ''),
                    event_data.get('session_id', '')
                )
            )
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            print(f"Error logging event: {e}")
        finally:
            cursor.close()
    
    def get_user_events(self, user_id: str, campaign_id: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get events for a user"""
        cursor = self.conn.cursor()
        try:
            if campaign_id:
                self._execute(cursor, 
                    "SELECT * FROM phishing_events WHERE user_id = ? AND campaign_id = ? ORDER BY timestamp DESC",
                    (user_id, campaign_id)
                )
            else:
                self._execute(cursor, 
                    "SELECT * FROM phishing_events WHERE user_id = ? ORDER BY timestamp DESC",
                    (user_id,)
                )
            rows = cursor.fetchall()
            columns = [desc[0] for desc in cursor.description]
            return [dict(zip(columns, row)) for row in rows]
        finally:
            cursor.close()
    
    # NEW METHODS FOR TRAINING SESSIONS
    def create_training_session(self, session_data: Dict[str, Any]):
        """Create a new training session (idempotent - won't fail if already exists)"""
        cursor = self.conn.cursor()
        try:
            # Check if session already exists
            self._execute(cursor, 
                "SELECT session_id FROM training_sessions WHERE session_id = ?",
                (session_data['session_id'],)
            )
            existing = cursor.fetchone()
            
            if existing:
                # Session already exists, skip creation
                return
            
            # Create new session
            self._execute(cursor, 
                """
                INSERT INTO training_sessions 
                (session_id, user_id, campaign_id, messages, rag_sources)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    session_data['session_id'],
                    session_data['user_id'],
                    session_data['campaign_id'],
                    json.dumps(session_data.get('messages', [])),
                    json.dumps(session_data.get('rag_sources', []))
                )
            )
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            print(f"Error creating training session: {e}")
        finally:
            cursor.close()
    
    def update_training_session(self, session_id: str, updates: Dict[str, Any]):
        """Update training session"""
        cursor = self.conn.cursor()
        try:
            set_clauses = []
            values = []
            
            if 'messages' in updates:
                set_clauses.append("messages = ?")
                values.append(json.dumps(updates['messages']))
            if 'completed_at' in updates:
                set_clauses.append("completed_at = ?")
                values.append(updates['completed_at'])
            if 'awareness_score' in updates:
                set_clauses.append("awareness_score = ?")
                values.append(updates['awareness_score'])
            if 'questions_asked' in updates:
                set_clauses.append("questions_asked = ?")
                values.append(updates['questions_asked'])
            if 'time_spent_seconds' in updates:
                set_clauses.append("time_spent_seconds = ?")
                values.append(updates['time_spent_seconds'])
            if 'rag_sources' in updates:
                set_clauses.append("rag_sources = ?")
                values.append(json.dumps(updates['rag_sources']))
            
            if set_clauses:
                values.append(session_id)
                query = f"UPDATE training_sessions SET {', '.join(set_clauses)} WHERE session_id = ?"
                self._execute(cursor, query, values)
                self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            print(f"Error updating training session: {e}")
        finally:
            cursor.close()
    
    def get_training_session(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Get training session by ID"""
        cursor = self.conn.cursor()
        try:
            self._execute(cursor, "SELECT * FROM training_sessions WHERE session_id = ?", (session_id,))
            row = cursor.fetchone()
            if row:
                columns = [desc[0] for desc in cursor.description]
                session = dict(zip(columns, row))
                session['messages'] = json.loads(session.get('messages', '[]'))
                session['rag_sources'] = json.loads(session.get('rag_sources', '[]'))
                return session
            return None
        finally:
            cursor.close()
    
    # NEW METHODS FOR USER ANALYTICS
    def update_user_analytics(self, user_id: str, updates: Dict[str, Any]):
        """Update or create user analytics"""
        cursor = self.conn.cursor()
        try:
            # Check if exists
            self._execute(cursor, "SELECT user_id FROM user_analytics WHERE user_id = ?", (user_id,))
            exists = cursor.fetchone()
            
            if exists:
                # Update
                set_clauses = []
                values = []
                for key, value in updates.items():
                    set_clauses.append(f"{key} = ?")
                    values.append(value)
                
                if set_clauses:
                    values.append(user_id)
                    query = f"UPDATE user_analytics SET {', '.join(set_clauses)} WHERE user_id = ?"
                    self._execute(cursor, query, values)
            else:
                # Insert
                columns = ['user_id'] + list(updates.keys())
                placeholders = ', '.join(['?'] * len(columns))
                values = [user_id] + list(updates.values())
                query = f"INSERT INTO user_analytics ({', '.join(columns)}) VALUES ({placeholders})"
                self._execute(cursor, query, values)
            
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            print(f"Error updating analytics: {e}")
        finally:
            cursor.close()
    
    def get_user_analytics(self, user_id: str) -> Optional[Dict[str, Any]]:
        """Get user analytics"""
        cursor = self.conn.cursor()
        try:
            self._execute(cursor, "SELECT * FROM user_analytics WHERE user_id = ?", (user_id,))
            row = cursor.fetchone()
            if row:
                columns = [desc[0] for desc in cursor.description]
                return dict(zip(columns, row))
            return None
        finally:
            cursor.close()
    
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()
            print("Database connection closed")


# Data models
class UserLog:
    """User log data model"""
    def __init__(self, user_id: str, action_type: str, action_data: Dict[str, Any]):
        self.user_id = user_id
        self.action_type = action_type
        self.action_data = action_data
        self.timestamp = datetime.utcnow()


class SimulationResult:
    """Simulation result data model"""
    def __init__(
        self,
        user_id: str,
        scenario_id: str,
        score: int,
        is_correct: bool,
        response_data: Dict[str, Any]
    ):
        self.user_id = user_id
        self.scenario_id = scenario_id
        self.score = score
        self.is_correct = is_correct
        self.response_data = response_data
        self.timestamp = datetime.utcnow()
