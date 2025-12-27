/**
 * Training Chat Component
 * RAG-powered interactive training with AI feedback
 */

import React, { useState, useEffect } from "react";
import { useNavigate, useSearchParams } from "react-router-dom";
import axios from "axios";

const API_BASE_URL = process.env.REACT_APP_API_URL || "http://localhost:8000";

function TrainingChat() {
  const [searchParams] = useSearchParams();
  const navigate = useNavigate();

  const [messages, setMessages] = useState([]);
  const [inputMessage, setInputMessage] = useState("");
  const [loading, setLoading] = useState(false);
  const [initializing, setInitializing] = useState(true);

  const sessionId = searchParams.get("session_id");
  const campaignId = searchParams.get("campaign_id");
  const userId = searchParams.get("user_id");

  useEffect(() => {
    startTraining();
  }, []);

  const startTraining = async () => {
    try {
      const response = await axios.post(`${API_BASE_URL}/api/training/start`, {
        session_id: sessionId,
        user_id: userId,
        campaign_id: campaignId,
      });

      setMessages([
        {
          role: "assistant",
          content: response.data.initial_feedback,
          rag_sources: response.data.rag_sources,
          timestamp: new Date().toISOString(),
        },
      ]);
    } catch (error) {
      console.error("Error starting training:", error);
      alert("Failed to start training session");
    } finally {
      setInitializing(false);
    }
  };

  const sendMessage = async () => {
    if (!inputMessage.trim()) return;

    const userMessage = {
      role: "user",
      content: inputMessage,
      timestamp: new Date().toISOString(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setInputMessage("");
    setLoading(true);

    try {
      const response = await axios.post(`${API_BASE_URL}/api/training/chat`, {
        training_session_id: sessionId,
        message: inputMessage,
      });

      const aiMessage = {
        role: "assistant",
        content: response.data.response,
        rag_sources: response.data.rag_sources,
        timestamp: new Date().toISOString(),
      };

      setMessages((prev) => [...prev, aiMessage]);
    } catch (error) {
      console.error("Error sending message:", error);
      alert("Failed to get AI response");
    } finally {
      setLoading(false);
    }
  };

  const completeTraining = async () => {
    try {
      const response = await axios.post(
        `${API_BASE_URL}/api/training/complete`,
        {
          training_session_id: sessionId,
        }
      );

      // Navigate to score display
      navigate(`/score?session_id=${sessionId}&score=${response.data.score}`);
    } catch (error) {
      console.error("Error completing training:", error);
      alert("Failed to complete training");
    }
  };

  if (initializing) {
    return (
      <div style={styles.container}>
        <div style={styles.loading}>
          <div style={styles.spinner}></div>
          <p>Initializing AI training session...</p>
        </div>
      </div>
    );
  }

  return (
    <div style={styles.container}>
      <div style={styles.header}>
        <h2 style={styles.title}>🎓 Phishing Awareness Training</h2>
        <p style={styles.subtitle}>
          Learn from your actions with AI-powered feedback
        </p>
      </div>

      <div style={styles.chatContainer}>
        <div style={styles.messagesArea}>
          {messages.map((msg, idx) => (
            <div
              key={idx}
              style={
                msg.role === "user" ? styles.userMessage : styles.aiMessage
              }
            >
              <div style={styles.messageHeader}>
                <strong>
                  {msg.role === "user" ? "👤 You" : "🤖 AI Trainer"}
                </strong>
                {msg.rag_sources && msg.rag_sources.length > 0 && (
                  <div style={styles.sources}>
                    📚 Sources: {msg.rag_sources.join(", ")}
                  </div>
                )}
              </div>
              <div style={styles.messageContent}>{msg.content}</div>
            </div>
          ))}
          {loading && (
            <div style={styles.aiMessage}>
              <div style={styles.typing}>AI is thinking...</div>
            </div>
          )}
        </div>

        <div style={styles.inputArea}>
          <input
            type="text"
            value={inputMessage}
            onChange={(e) => setInputMessage(e.target.value)}
            onKeyPress={(e) => e.key === "Enter" && sendMessage()}
            placeholder="Ask a question about phishing..."
            style={styles.input}
            disabled={loading}
          />
          <button
            onClick={sendMessage}
            style={styles.sendButton}
            disabled={loading || !inputMessage.trim()}
          >
            Send
          </button>
        </div>

        <div style={styles.actions}>
          <button onClick={completeTraining} style={styles.completeButton}>
            Complete Training & View Score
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
  },
  header: {
    textAlign: "center",
    marginBottom: "30px",
    padding: "20px",
    background: "white",
    borderRadius: "12px",
    boxShadow: "0 2px 8px rgba(0,0,0,0.1)",
  },
  title: {
    fontSize: "28px",
    color: "#333",
    margin: "0 0 10px 0",
  },
  subtitle: {
    color: "#666",
    margin: 0,
  },
  chatContainer: {
    maxWidth: "800px",
    margin: "0 auto",
    background: "white",
    borderRadius: "12px",
    boxShadow: "0 2px 8px rgba(0,0,0,0.1)",
    display: "flex",
    flexDirection: "column",
    height: "calc(100vh - 200px)",
  },
  messagesArea: {
    flex: 1,
    overflowY: "auto",
    padding: "20px",
    display: "flex",
    flexDirection: "column",
    gap: "15px",
  },
  userMessage: {
    alignSelf: "flex-end",
    maxWidth: "70%",
    background: "#667eea",
    color: "white",
    padding: "12px 16px",
    borderRadius: "12px 12px 0 12px",
  },
  aiMessage: {
    alignSelf: "flex-start",
    maxWidth: "80%",
    background: "#f0f0f0",
    padding: "12px 16px",
    borderRadius: "12px 12px 12px 0",
  },
  messageHeader: {
    marginBottom: "8px",
    fontSize: "14px",
  },
  sources: {
    fontSize: "12px",
    color: "#666",
    marginTop: "4px",
    fontStyle: "italic",
  },
  messageContent: {
    lineHeight: "1.5",
  },
  typing: {
    fontStyle: "italic",
    color: "#999",
  },
  inputArea: {
    display: "flex",
    gap: "10px",
    padding: "20px",
    borderTop: "1px solid #eee",
  },
  input: {
    flex: 1,
    padding: "12px",
    border: "1px solid #ddd",
    borderRadius: "8px",
    fontSize: "14px",
    outline: "none",
  },
  sendButton: {
    padding: "12px 24px",
    background: "#667eea",
    color: "white",
    border: "none",
    borderRadius: "8px",
    cursor: "pointer",
    fontWeight: "600",
  },
  actions: {
    padding: "20px",
    borderTop: "1px solid #eee",
    textAlign: "center",
  },
  completeButton: {
    padding: "14px 32px",
    background: "#10b981",
    color: "white",
    border: "none",
    borderRadius: "8px",
    fontSize: "16px",
    fontWeight: "600",
    cursor: "pointer",
  },
  loading: {
    display: "flex",
    flexDirection: "column",
    alignItems: "center",
    justifyContent: "center",
    height: "100vh",
    gap: "20px",
  },
  spinner: {
    width: "50px",
    height: "50px",
    border: "4px solid #f3f3f3",
    borderTop: "4px solid #667eea",
    borderRadius: "50%",
    animation: "spin 1s linear infinite",
  },
};

export default TrainingChat;
