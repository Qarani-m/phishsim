/**
 * Score Display Component
 * Shows awareness score breakdown with visual feedback
 */

import React, { useState, useEffect } from "react";
import { useNavigate, useSearchParams } from "react-router-dom";

function ScoreDisplay() {
  const [searchParams] = useSearchParams();
  const navigate = useNavigate();

  const score = parseInt(searchParams.get("score") || "0");
  const sessionId = searchParams.get("session_id");

  const getScoreColor = (score) => {
    if (score >= 90) return "#10b981";
    if (score >= 80) return "#3b82f6";
    if (score >= 70) return "#f59e0b";
    if (score >= 60) return "#ef4444";
    return "#dc2626";
  };

  const getGrade = (score) => {
    if (score >= 90) return "A - Excellent";
    if (score >= 80) return "B - Good";
    if (score >= 70) return "C - Fair";
    if (score >= 60) return "D - Needs Improvement";
    return "F - High Risk";
  };

  const getRecommendations = (score) => {
    if (score >= 90) {
      return [
        "Excellent awareness! Keep up the good work.",
        "Continue to stay vigilant with all emails.",
        "Share your knowledge with colleagues.",
      ];
    } else if (score >= 70) {
      return [
        "Good job completing the training.",
        "Review the phishing indicators regularly.",
        "Practice identifying suspicious emails.",
        "When in doubt, verify through official channels.",
      ];
    } else {
      return [
        "Important: Review all training materials carefully.",
        "Never click links in unexpected emails.",
        "Always verify requests through known channels.",
        "Report suspicious emails immediately.",
        "Complete additional training modules.",
      ];
    }
  };

  return (
    <div style={styles.container}>
      <div style={styles.card}>
        <div style={styles.header}>
          <h2 style={styles.title}>Training Complete! 🎉</h2>
          <p style={styles.subtitle}>Your Phishing Awareness Score</p>
        </div>

        <div
          style={{ ...styles.scoreCircle, borderColor: getScoreColor(score) }}
        >
          <div style={{ ...styles.scoreValue, color: getScoreColor(score) }}>
            {score}
          </div>
          <div style={styles.scoreMax}>/100</div>
          <div style={styles.grade}>{getGrade(score)}</div>
        </div>

        <div style={styles.breakdown}>
          <h3 style={styles.sectionTitle}>Score Breakdown</h3>

          <div style={styles.breakdownItem}>
            <div style={styles.itemLabel}>
              <span style={styles.icon}>❌</span>
              Clicked phishing link
            </div>
            <div style={styles.itemValue}>-20 points</div>
          </div>

          <div style={styles.breakdownItem}>
            <div style={styles.itemLabel}>
              <span style={styles.icon}>🔑</span>
              Entered credentials
            </div>
            <div style={styles.itemValue}>-30 points</div>
          </div>

          <div style={styles.breakdownItem}>
            <div style={styles.itemLabel}>
              <span style={styles.icon}>✅</span>
              Completed training
            </div>
            <div style={{ ...styles.itemValue, color: "#10b981" }}>
              +12 points
            </div>
          </div>

          <div style={styles.breakdownItem}>
            <div style={styles.itemLabel}>
              <span style={styles.icon}>💬</span>
              Asked questions
            </div>
            <div style={{ ...styles.itemValue, color: "#10b981" }}>
              +8 points
            </div>
          </div>

          <div style={styles.breakdownItem}>
            <div style={styles.itemLabel}>
              <span style={styles.icon}>⏱️</span>
              Engaged with training (2+ min)
            </div>
            <div style={{ ...styles.itemValue, color: "#10b981" }}>
              +5 points
            </div>
          </div>
        </div>

        <div style={styles.recommendations}>
          <h3 style={styles.sectionTitle}>Recommendations</h3>
          <ul style={styles.list}>
            {getRecommendations(score).map((rec, idx) => (
              <li key={idx} style={styles.listItem}>
                {rec}
              </li>
            ))}
          </ul>
        </div>

        <div style={styles.keyTakeaways}>
          <h3 style={styles.sectionTitle}>Key Takeaways</h3>
          <div style={styles.takeaway}>
            <strong>🚨 Remember:</strong> IT never asks for passwords via email
          </div>
          <div style={styles.takeaway}>
            <strong>🔍 Always verify:</strong> Check sender email addresses
            carefully
          </div>
          <div style={styles.takeaway}>
            <strong>📞 When in doubt:</strong> Call using known phone numbers,
            not ones in emails
          </div>
          <div style={styles.takeaway}>
            <strong>📧 Report:</strong> Forward suspicious emails to
            security@company.co.ke
          </div>
        </div>

        <div style={styles.actions}>
          <button onClick={() => navigate("/")} style={styles.homeButton}>
            Return to Dashboard
          </button>
          <button onClick={() => navigate("/")} style={styles.retryButton}>
            Try Another Simulation
          </button>
        </div>
      </div>
    </div>
  );
}

const styles = {
  container: {
    minHeight: "100vh",
    background: "#f5f7fa",
    padding: "20px",
    display: "flex",
    alignItems: "center",
    justifyContent: "center",
  },
  card: {
    background: "white",
    borderRadius: "12px",
    boxShadow: "0 4px 12px rgba(0,0,0,0.1)",
    padding: "40px",
    maxWidth: "700px",
    width: "100%",
  },
  header: {
    textAlign: "center",
    marginBottom: "30px",
  },
  title: {
    fontSize: "28px",
    color: "#333",
    margin: "0 0 10px 0",
  },
  subtitle: {
    color: "#666",
    fontSize: "16px",
    margin: 0,
  },
  scoreCircle: {
    width: "200px",
    height: "200px",
    borderRadius: "50%",
    border: "8px solid",
    display: "flex",
    flexDirection: "column",
    alignItems: "center",
    justifyContent: "center",
    margin: "0 auto 40px",
    position: "relative",
  },
  scoreValue: {
    fontSize: "64px",
    fontWeight: "bold",
    lineHeight: 1,
  },
  scoreMax: {
    fontSize: "24px",
    color: "#999",
    marginTop: "-10px",
  },
  grade: {
    position: "absolute",
    bottom: "-35px",
    fontSize: "18px",
    fontWeight: "600",
    color: "#666",
  },
  breakdown: {
    marginBottom: "30px",
  },
  sectionTitle: {
    fontSize: "20px",
    color: "#333",
    marginBottom: "15px",
    paddingBottom: "10px",
    borderBottom: "2px solid #eee",
  },
  breakdownItem: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    padding: "12px",
    background: "#f9fafb",
    borderRadius: "8px",
    marginBottom: "8px",
  },
  itemLabel: {
    display: "flex",
    alignItems: "center",
    gap: "10px",
    fontSize: "14px",
    color: "#333",
  },
  icon: {
    fontSize: "20px",
  },
  itemValue: {
    fontSize: "16px",
    fontWeight: "600",
    color: "#ef4444",
  },
  recommendations: {
    marginBottom: "30px",
  },
  list: {
    margin: 0,
    paddingLeft: "20px",
  },
  listItem: {
    marginBottom: "8px",
    color: "#555",
    lineHeight: "1.6",
  },
  keyTakeaways: {
    background: "#f0f9ff",
    padding: "20px",
    borderRadius: "8px",
    marginBottom: "30px",
  },
  takeaway: {
    padding: "10px 0",
    borderBottom: "1px solid #e0f2fe",
    fontSize: "14px",
    color: "#333",
  },
  actions: {
    display: "flex",
    gap: "15px",
    justifyContent: "center",
  },
  homeButton: {
    padding: "14px 28px",
    background: "#667eea",
    color: "white",
    border: "none",
    borderRadius: "8px",
    fontSize: "16px",
    fontWeight: "600",
    cursor: "pointer",
  },
  retryButton: {
    padding: "14px 28px",
    background: "white",
    color: "#667eea",
    border: "2px solid #667eea",
    borderRadius: "8px",
    fontSize: "16px",
    fontWeight: "600",
    cursor: "pointer",
  },
};

export default ScoreDisplay;
