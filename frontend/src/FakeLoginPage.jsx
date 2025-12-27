/**
 * Fake Login Page Component
 * Simulates credential capture for phishing awareness
 */

import React, { useState, useEffect } from "react";
import { useNavigate, useSearchParams } from "react-router-dom";
import axios from "axios";

const API_BASE_URL = process.env.REACT_APP_API_URL || "http://localhost:8000";

function FakeLoginPage() {
  const [searchParams] = useSearchParams();
  const navigate = useNavigate();

  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false);

  const sessionId = searchParams.get("session_id");
  const campaignId = searchParams.get("campaign_id");
  const userId = searchParams.get("user_id");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);

    try {
      // Log credential entry (not storing actual credentials)
      await axios.post(`${API_BASE_URL}/api/phish/submit-creds`, {
        session_id: sessionId,
        user_id: userId,
        campaign_id: campaignId,
      });

      // Redirect to training
      navigate(
        `/training?session_id=${sessionId}&campaign_id=${campaignId}&user_id=${userId}`
      );
    } catch (error) {
      console.error("Error:", error);
      alert("An error occurred. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={styles.container}>
      <div style={styles.card}>
        <div style={styles.header}>
          <div style={styles.logo}>🔐</div>
          <h2 style={styles.title}>Sign In</h2>
          <p style={styles.subtitle}>Enter your credentials to continue</p>
        </div>

        <form onSubmit={handleSubmit} style={styles.form}>
          <div style={styles.inputGroup}>
            <label style={styles.label}>Email Address</label>
            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              style={styles.input}
              placeholder="your.email@example.com"
              required
            />
          </div>

          <div style={styles.inputGroup}>
            <label style={styles.label}>Password</label>
            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              style={styles.input}
              placeholder="Enter your password"
              required
            />
          </div>

          <button type="submit" style={styles.button} disabled={loading}>
            {loading ? "Signing in..." : "Sign In"}
          </button>

          <div style={styles.footer}>
            <a href="#" style={styles.link}>
              Forgot password?
            </a>
          </div>
        </form>
      </div>

      <div style={styles.disclaimer}>
        🎣 This is a phishing simulation for training purposes
      </div>
    </div>
  );
}

const styles = {
  container: {
    minHeight: "100vh",
    display: "flex",
    flexDirection: "column",
    alignItems: "center",
    justifyContent: "center",
    background: "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
    padding: "20px",
  },
  card: {
    background: "white",
    borderRadius: "12px",
    boxShadow: "0 10px 40px rgba(0,0,0,0.1)",
    padding: "40px",
    width: "100%",
    maxWidth: "400px",
  },
  header: {
    textAlign: "center",
    marginBottom: "30px",
  },
  logo: {
    fontSize: "48px",
    marginBottom: "10px",
  },
  title: {
    fontSize: "24px",
    fontWeight: "bold",
    color: "#333",
    margin: "10px 0",
  },
  subtitle: {
    color: "#666",
    fontSize: "14px",
  },
  form: {
    display: "flex",
    flexDirection: "column",
    gap: "20px",
  },
  inputGroup: {
    display: "flex",
    flexDirection: "column",
    gap: "8px",
  },
  label: {
    fontSize: "14px",
    fontWeight: "500",
    color: "#333",
  },
  input: {
    padding: "12px",
    border: "1px solid #ddd",
    borderRadius: "6px",
    fontSize: "14px",
    transition: "border-color 0.3s",
    outline: "none",
  },
  button: {
    padding: "14px",
    background: "#667eea",
    color: "white",
    border: "none",
    borderRadius: "6px",
    fontSize: "16px",
    fontWeight: "600",
    cursor: "pointer",
    transition: "background 0.3s",
    marginTop: "10px",
  },
  footer: {
    textAlign: "center",
    marginTop: "10px",
  },
  link: {
    color: "#667eea",
    fontSize: "14px",
    textDecoration: "none",
  },
  disclaimer: {
    marginTop: "20px",
    padding: "12px 20px",
    background: "rgba(255,255,255,0.2)",
    borderRadius: "8px",
    color: "white",
    fontSize: "14px",
    textAlign: "center",
  },
};

export default FakeLoginPage;
