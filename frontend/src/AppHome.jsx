/**
 * PhishSim React Frontend - Main App Component
 * Interactive Phishing Simulator User Interface
 */

import React, { useState, useEffect } from 'react';
import './App.css';
import axios from 'axios';

// API Configuration
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

// Main App Component
function App() {
  const [user, setUser] = useState(null);
  const [currentScenario, setCurrentScenario] = useState(null);
  const [userResponse, setUserResponse] = useState({
    isPhishing: null,
    selectedIndicators: [],
    confidence: 50,
    startTime: null
  });
  const [feedback, setFeedback] = useState(null);
  const [statistics, setStatistics] = useState(null);
  const [loading, setLoading] = useState(false);
  const [view, setView] = useState('home'); // home, simulation, feedback, stats

  // Initialize user (simplified - in production use proper auth)
  useEffect(() => {
    const savedUser = localStorage.getItem('phishsim_user');
    if (savedUser) {
      setUser(JSON.parse(savedUser));
    }
  }, []);

  // Register User
  const handleRegister = async (email, name) => {
    try {
      const response = await axios.post(`${API_BASE_URL}/api/users/register`, {
        email,
        name,
        organization: 'Demo Organization'
      });
      
      const userData = response.data;
      setUser(userData);
      localStorage.setItem('phishsim_user', JSON.stringify(userData));
      alert('Registration successful!');
    } catch (error) {
      console.error('Registration error:', error);
      alert('Registration failed. Please try again.');
    }
  };

  // Start Simulation
  const startSimulation = async (difficulty = 'medium') => {
    setLoading(true);
    try {
      // Map difficulty to templates - select only templates matching the chosen difficulty
      const templatesByDifficulty = {
        easy: ['public_bank', 'maxis_verify'],
        medium: ['tng_alert', 'maybank_security', 'epf_update', 'lhdn_tax'],
        hard: ['payroll_hr', 'ceo_fraud']
      };

      const templates = templatesByDifficulty[difficulty.toLowerCase()] || templatesByDifficulty.medium;
      const randomTemplate = templates[Math.floor(Math.random() * templates.length)];

      const response = await axios.post(`${API_BASE_URL}/api/campaigns/create`, {
        template_name: randomTemplate,
        user_id: user.user_id,
        difficulty: difficulty
      });

      // Transform campaign data to match scenario format
      const scenario = {
        scenario_id: response.data.campaign_id,
        scenario_type: response.data.phishing_type,
        email_subject: response.data.email_subject,
        email_body: response.data.email_body,
        sender_email: response.data.sender_email,
        sender_display_name: response.data.sender_name,
        difficulty_level: response.data.difficulty,
        indicators: response.data.indicators
      };

      setCurrentScenario(scenario);
      setUserResponse({
        isPhishing: null,
        selectedIndicators: [],
        confidence: 50,
        startTime: new Date()
      });
      setView('simulation');
      setFeedback(null);
    } catch (error) {
      console.error('Error loading scenario:', error);
      alert('Failed to load scenario');
    } finally {
      setLoading(false);
    }
  };
// regarding the screenshots, am afraid there wont be much to screenshot since the project was already complete, ie. give 
  // Submit Response
  const submitResponse = async () => {
    if (userResponse.isPhishing === null) {
      alert('Please select whether this is a phishing attempt');
      return;
    }

    setLoading(true);
    try {
      const timeTaken = Math.floor((new Date() - userResponse.startTime) / 1000);
      
      const response = await axios.post(`${API_BASE_URL}/api/simulate/submit`, {
        user_id: user.user_id,
        scenario_id: currentScenario.scenario_id,
        is_phishing_identified: userResponse.isPhishing,
        identified_indicators: userResponse.selectedIndicators,
        time_taken_seconds: timeTaken,
        confidence_level: userResponse.confidence
      });
      
      setFeedback(response.data);
      setView('feedback');
      loadStatistics(); // Refresh stats
    } catch (error) {
      console.error('Error submitting response:', error);
      alert('Failed to submit response');
    } finally {
      setLoading(false);
    }
  };

  // Load Statistics
  const loadStatistics = async () => {
    if (!user) return;

    try {
      const response = await axios.get(`${API_BASE_URL}/api/users/${user.user_id}/statistics`);
      const stats = response.data;
      setStatistics({
        total_simulations: stats.total_simulations || 0,
        average_score: stats.average_score || 0,
        success_rate: stats.success_rate || 0,
        recent_scores: stats.recent_scores || []
      });
    } catch (error) {
      console.error('Error loading statistics:', error);
    }
  };

  // Toggle Indicator Selection
  const toggleIndicator = (indicator) => {
    setUserResponse(prev => ({
      ...prev,
      selectedIndicators: prev.selectedIndicators.includes(indicator)
        ? prev.selectedIndicators.filter(i => i !== indicator)
        : [...prev.selectedIndicators, indicator]
    }));
  };

  // Render Components
  if (!user) {
    return <RegistrationView onRegister={handleRegister} />;
  }

  return (
    <div className="App">
      <Header user={user} onLogout={() => { setUser(null); localStorage.removeItem('phishsim_user'); }} />
      
      <Navigation 
        currentView={view} 
        onViewChange={setView} 
        onLoadStats={loadStatistics}
      />

      {view === 'home' && (
        <HomeView 
          user={user} 
          onStartSimulation={startSimulation}
          statistics={statistics}
        />
      )}

      {view === 'simulation' && currentScenario && (
        <SimulationView
          scenario={currentScenario}
          userResponse={userResponse}
          setUserResponse={setUserResponse}
          onSubmit={submitResponse}
          onToggleIndicator={toggleIndicator}
          loading={loading}
        />
      )}

      {view === 'feedback' && feedback && (
        <FeedbackView
          feedback={feedback}
          scenario={currentScenario}
          onNextSimulation={() => startSimulation()}
          onBackHome={() => setView('home')}
        />
      )}

      {view === 'stats' && (
        <StatisticsView
          statistics={statistics}
          onLoadStats={loadStatistics}
        />
      )}
    </div>
  );
}

// ============ HELPER FUNCTIONS ============

// Convert URLs in text to clickable links
function convertLinksToClickable(text) {
  if (!text) return '';

  // Escape HTML to prevent XSS
  const escaped = text
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#039;');

  // Convert URLs to clickable links
  const urlRegex = /(https?:\/\/[^\s]+)/g;
  const withLinks = escaped.replace(urlRegex, '<a href="$1" target="_blank" rel="noopener noreferrer" class="phishing-link">$1</a>');

  // Preserve line breaks
  const withBreaks = withLinks.replace(/\n/g, '<br>');

  return withBreaks;
}

// ============ SUB-COMPONENTS ============

// Header Component
function Header({ user, onLogout }) {
  return (
    <header className="app-header">
      <div className="header-content">
        <h1>🎣 PhishSim</h1>
        <p className="tagline">Interactive Phishing Awareness Training</p>
      </div>
      <div className="user-info">
        <span>👤 {user.name}</span>
        <button onClick={onLogout} className="logout-btn">Logout</button>
      </div>
    </header>
  );
}

// Navigation Component
function Navigation({ currentView, onViewChange, onLoadStats }) {
  return (
    <nav className="navigation">
      <button 
        className={currentView === 'home' ? 'active' : ''}
        onClick={() => onViewChange('home')}
      >
        🏠 Home
      </button>
      <button 
        className={currentView === 'stats' ? 'active' : ''}
        onClick={() => { onLoadStats(); onViewChange('stats'); }}
      >
        📊 Statistics
      </button>
    </nav>
  );
}

// Registration View
function RegistrationView({ onRegister }) {
  const [email, setEmail] = useState('');
  const [name, setName] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (email && name) {
      onRegister(email, name);
    }
  };

  return (
    <div className="registration-view">
      <div className="registration-card">
        <h2>Welcome to PhishSim</h2>
        <p>Register to start your phishing awareness training</p>
        
        <form onSubmit={handleSubmit}>
          <input
            type="text"
            placeholder="Your Name"
            value={name}
            onChange={(e) => setName(e.target.value)}
            required
          />
          <input
            type="email"
            placeholder="Email Address"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
          />
          <button type="submit" className="primary-btn">Register</button>
        </form>
      </div>
    </div>
  );
}

// Home View
function HomeView({ user, onStartSimulation, statistics }) {
  return (
    <div className="home-view">
      <section className="welcome-section">
        <h2>Welcome back, {user.name}! 👋</h2>
        <p>Ready to test your phishing detection skills?</p>
      </section>

      {statistics && (
        <section className="quick-stats">
          <div className="stat-card">
            <h3>{statistics.total_simulations}</h3>
            <p>Simulations Completed</p>
          </div>
          <div className="stat-card">
            <h3>{statistics.average_score}%</h3>
            <p>Average Score</p>
          </div>
          <div className="stat-card">
            <h3>{statistics.success_rate}%</h3>
            <p>Success Rate</p>
          </div>
        </section>
      )}

      <section className="difficulty-selection">
        <h3>Choose Difficulty Level</h3>
        <div className="difficulty-buttons">
          <button 
            className="difficulty-btn easy"
            onClick={() => onStartSimulation('easy')}
          >
            <span className="emoji">🟢</span>
            <h4>Easy</h4>
            <p>Obvious phishing indicators</p>
          </button>
          
          <button 
            className="difficulty-btn medium"
            onClick={() => onStartSimulation('medium')}
          >
            <span className="emoji">🟡</span>
            <h4>Medium</h4>
            <p>Moderate sophistication</p>
          </button>
          
          <button 
            className="difficulty-btn hard"
            onClick={() => onStartSimulation('hard')}
          >
            <span className="emoji">🔴</span>
            <h4>Hard</h4>
            <p>Advanced phishing tactics</p>
          </button>
        </div>
      </section>
    </div>
  );
}

// Simulation View
function SimulationView({ 
  scenario, 
  userResponse, 
  setUserResponse, 
  onSubmit, 
  onToggleIndicator,
  loading 
}) {
  const possibleIndicators = [
    'Suspicious sender domain',
    'Generic greeting',
    'Urgent language',
    'Spelling/grammar errors',
    'Unexpected attachment',
    'Request for credentials',
    'Threatening tone',
    'Mismatched URLs',
    'Too good to be true offer'
  ];

  return (
    <div className="simulation-view">
      <div className="scenario-display">
        <div className="email-header">
          <div className="email-field">
            <strong>From:</strong> {scenario.sender_display_name} &lt;{scenario.sender_email}&gt;
          </div>
          <div className="email-field">
            <strong>Subject:</strong> {scenario.email_subject}
          </div>
          <div className="difficulty-badge">{scenario.difficulty_level}</div>
        </div>
        
        <div className="email-body">
          <div className="email-text" dangerouslySetInnerHTML={{ __html: convertLinksToClickable(scenario.email_body) }} />
        </div>
      </div>

      <div className="response-panel">
        <h3>Your Analysis</h3>
        
        <div className="question">
          <label>Is this a phishing attempt?</label>
          <div className="binary-choice">
            <button
              className={userResponse.isPhishing === true ? 'selected' : ''}
              onClick={() => setUserResponse(prev => ({ ...prev, isPhishing: true }))}
            >
              ✅ Yes, Phishing
            </button>
            <button
              className={userResponse.isPhishing === false ? 'selected' : ''}
              onClick={() => setUserResponse(prev => ({ ...prev, isPhishing: false }))}
            >
              ❌ No, Legitimate
            </button>
          </div>
        </div>

        <div className="indicators-selection">
          <label>Select indicators you identified:</label>
          <div className="indicator-grid">
            {possibleIndicators.map(indicator => (
              <button
                key={indicator}
                className={`indicator-btn ${userResponse.selectedIndicators.includes(indicator) ? 'selected' : ''}`}
                onClick={() => onToggleIndicator(indicator)}
              >
                {indicator}
              </button>
            ))}
          </div>
        </div>

        <div className="confidence-slider">
          <label>Confidence Level: {userResponse.confidence}%</label>
          <input
            type="range"
            min="0"
            max="100"
            value={userResponse.confidence}
            onChange={(e) => setUserResponse(prev => ({ 
              ...prev, 
              confidence: parseInt(e.target.value) 
            }))}
          />
        </div>

        <button 
          className="submit-btn"
          onClick={onSubmit}
          disabled={loading || userResponse.isPhishing === null}
        >
          {loading ? 'Analyzing...' : 'Submit Response'}
        </button>
      </div>
    </div>
  );
}

// Feedback View
function FeedbackView({ feedback, scenario, onNextSimulation, onBackHome }) {
  return (
    <div className="feedback-view">
      <div className="score-display">
        <div className={`score-circle ${getScoreClass(feedback.score)}`}>
          <span className="score-value">{feedback.score}</span>
          <span className="score-label">/100</span>
        </div>
      </div>

      <div className="feedback-content">
        <section className="feedback-section">
          <h3>🎯 Your Result</h3>
          <p className="grade-display">{feedback.grade}</p>
        </section>

        <section className="feedback-section">
          <h3>📊 Score Breakdown</h3>
          <div className="breakdown-list">
            {feedback.breakdown && feedback.breakdown.map((item, idx) => (
              <div key={idx} className="breakdown-item">
                <span className="breakdown-action">{item.action}</span>
                <span className={`breakdown-points ${item.points > 0 ? 'positive' : 'negative'}`}>
                  {item.points > 0 ? '+' : ''}{item.points} points
                </span>
              </div>
            ))}
          </div>
        </section>

        <section className="feedback-section">
          <h3>🤖 AI Analysis</h3>
          <p className="feedback-text">{feedback.feedback.feedback_text}</p>
        </section>

        <section className="feedback-section strengths">
          <h3>✅ Strengths</h3>
          <ul>
            {feedback.feedback.strengths && feedback.feedback.strengths.map((strength, idx) => (
              <li key={idx}>{strength}</li>
            ))}
          </ul>
        </section>

        <section className="feedback-section improvements">
          <h3>📈 Areas for Improvement</h3>
          <ul>
            {feedback.feedback.areas_for_improvement && feedback.feedback.areas_for_improvement.map((area, idx) => (
              <li key={idx}>{area}</li>
            ))}
          </ul>
          {feedback.missed_indicators && feedback.missed_indicators.length > 0 && (
            <div className="missed-indicators">
              <p><strong>Phishing indicators you missed:</strong></p>
              <ul>
                {feedback.missed_indicators.map((indicator, idx) => (
                  <li key={idx} className="missed-indicator">⚠️ {indicator}</li>
                ))}
              </ul>
            </div>
          )}
        </section>

        <section className="feedback-section resources">
          <h3>📚 Additional Resources</h3>
          {feedback.feedback.additional_resources.length > 0 ? (
            <ul>
              {feedback.feedback.additional_resources.map((resource, idx) => (
                <li key={idx}>
                  <a href={resource.url}>{resource.title}</a>
                  <span className="resource-source">({resource.source})</span>
                </li>
              ))}
            </ul>
          ) : (
            <p>Continue practicing to improve your skills!</p>
          )}
        </section>
      </div>

      <div className="action-buttons">
        <button onClick={onNextSimulation} className="primary-btn">
          Next Simulation
        </button>
        <button onClick={onBackHome} className="secondary-btn">
          Back to Home
        </button>
      </div>
    </div>
  );
}

// Statistics View
function StatisticsView({ statistics, onLoadStats }) {
  useEffect(() => {
    onLoadStats();
  }, []);

  if (!statistics) {
    return <div className="loading">Loading statistics...</div>;
  }

  return (
    <div className="statistics-view">
      <h2>Your Performance Statistics</h2>
      
      <div className="stats-grid">
        <div className="stat-card large">
          <h3>{statistics.total_simulations}</h3>
          <p>Total Simulations</p>
        </div>
        <div className="stat-card large">
          <h3>{statistics.average_score}%</h3>
          <p>Average Score</p>
        </div>
        <div className="stat-card large">
          <h3>{statistics.success_rate}%</h3>
          <p>Success Rate</p>
        </div>
      </div>

      <section className="recent-performance">
        <h3>Recent Performance</h3>
        <div className="performance-chart">
          {statistics.recent_scores.map((item, idx) => (
            <div key={idx} className="performance-bar">
              <span className="date">{new Date(item.created_at).toLocaleDateString()}</span>
              <div className="bar-container">
                <div 
                  className={`bar ${getScoreClass(item.score)}`}
                  style={{ width: `${item.score}%` }}
                >
                  {item.score}%
                </div>
              </div>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}

// Helper Functions
function getScoreClass(score) {
  if (score >= 80) return 'excellent';
  if (score >= 60) return 'good';
  if (score >= 40) return 'fair';
  return 'poor';
}

export default App;
