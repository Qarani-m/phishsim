import React, { useState, useEffect } from "react";
import axios from "axios";
import "./App.css";

const API_BASE_URL = process.env.REACT_APP_API_URL || "http://localhost:8000";

function AdminDashboard() {
  const [templates, setTemplates] = useState([]);
  const [campaigns, setCampaigns] = useState([]);
  const [loading, setLoading] = useState(false);
  const [newCampaign, setNewCampaign] = useState({
    template_name: "",
    user_id: "",
    difficulty: "medium",
  });
  const [createdLink, setCreatedLink] = useState(null);

  useEffect(() => {
    fetchTemplates();
    fetchCampaigns();
  }, []);

  const fetchTemplates = async () => {
    try {
      const response = await axios.get(`${API_BASE_URL}/api/templates`);
      setTemplates(response.data);
      if (response.data.length > 0) {
        setNewCampaign((prev) => ({
          ...prev,
          template_name: response.data[0].id,
        }));
      }
    } catch (error) {
      console.error("Error fetching templates:", error);
      // Fallback templates if API fails
      setTemplates([
        { id: "tng_alert", name: "Touch 'n Go eWallet Transaction Alert" },
        { id: "maybank_security", name: "Maybank Security Update" },
        { id: "lhdn_tax", name: "LHDN Tax Compliance" },
      ]);
    }
  };

  const fetchCampaigns = async () => {
    try {
      const response = await axios.get(`${API_BASE_URL}/api/campaigns`);
      setCampaigns(response.data);
    } catch (error) {
      console.error("Error fetching campaigns:", error);
    }
  };

  const handleCreateCampaign = async (e) => {
    e.preventDefault();
    setLoading(true);
    setCreatedLink(null);
    try {
      const response = await axios.post(
        `${API_BASE_URL}/api/campaigns/create`,
        newCampaign
      );
      setCreatedLink(response.data.tracking_link);
      fetchCampaigns(); // Refresh list
      alert("Campaign created successfully!");
    } catch (error) {
      console.error("Error creating campaign:", error);
      alert("Failed to create campaign");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="admin-dashboard" style={styles.container}>
      <header style={styles.header}>
        <h1>🛡️ PhishSim Admin Dashboard</h1>
        <p>Manage phishing simulation campaigns</p>
      </header>

      <div style={styles.grid}>
        <div style={styles.card}>
          <h2>🚀 Launch New Campaign</h2>
          <form onSubmit={handleCreateCampaign} style={styles.form}>
            <div style={styles.formGroup}>
              <label>Select Template</label>
              <select
                value={newCampaign.template_name}
                onChange={(e) =>
                  setNewCampaign({
                    ...newCampaign,
                    template_name: e.target.value,
                  })
                }
                style={styles.input}
                required
              >
                <option value="">Select a template...</option>
                {templates.map((t) => (
                  <option key={t.id} value={t.id}>
                    {t.name} ({t.difficulty})
                  </option>
                ))}
              </select>
            </div>

            <div style={styles.formGroup}>
              <label>Target User ID</label>
              <input
                type="text"
                value={newCampaign.user_id}
                onChange={(e) =>
                  setNewCampaign({ ...newCampaign, user_id: e.target.value })
                }
                placeholder="e.g. employee-001"
                style={styles.input}
                required
              />
            </div>

            <button type="submit" style={styles.button} disabled={loading}>
              {loading ? "Creating..." : "Create Campaign"}
            </button>
          </form>

          {createdLink && (
            <div style={styles.resultBox}>
              <h3>✅ Campaign Created!</h3>
              <p>Send this link to the user:</p>
              <code style={styles.code}>{createdLink}</code>
              <button
                onClick={() => navigator.clipboard.writeText(createdLink)}
                style={styles.copyBtn}
              >
                Copy Link
              </button>
            </div>
          )}
        </div>

        <div style={styles.card}>
          <h2>📋 Active Campaigns</h2>
          <div style={styles.list}>
            {campaigns.length === 0 ? (
              <p>No active campaigns found.</p>
            ) : (
              <table style={styles.table}>
                <thead>
                  <tr>
                    <th>ID</th>
                    <th>User</th>
                    <th>Template</th>
                    <th>Status</th>
                  </tr>
                </thead>
                <tbody>
                  {campaigns.slice(0, 10).map((c) => (
                    <tr key={c.campaign_id}>
                      <td>{c.campaign_id.substring(0, 8)}...</td>
                      <td>{c.user_id}</td>
                      <td>{c.template_id}</td>
                      <td>
                        <span
                          style={
                            c.status === "completed"
                              ? styles.badgeSuccess
                              : styles.badgePending
                          }
                        >
                          {c.status || "Active"}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

const styles = {
  container: {
    padding: "20px",
    maxWidth: "1200px",
    margin: "0 auto",
    fontFamily: '"Segoe UI", Roboto, sans-serif',
  },
  header: {
    marginBottom: "30px",
    borderBottom: "1px solid #eee",
    paddingBottom: "20px",
  },
  grid: {
    display: "grid",
    gridTemplateColumns: "repeat(auto-fit, minmax(400px, 1fr))",
    gap: "20px",
  },
  card: {
    background: "white",
    borderRadius: "8px",
    padding: "20px",
    boxShadow: "0 2px 4px rgba(0,0,0,0.1)",
  },
  form: {
    display: "flex",
    flexDirection: "column",
    gap: "15px",
  },
  formGroup: {
    display: "flex",
    flexDirection: "column",
    gap: "5px",
  },
  input: {
    padding: "10px",
    borderRadius: "4px",
    border: "1px solid #ddd",
  },
  button: {
    padding: "12px",
    background: "#007bff",
    color: "white",
    border: "none",
    borderRadius: "4px",
    cursor: "pointer",
    fontWeight: "bold",
  },
  resultBox: {
    marginTop: "20px",
    padding: "15px",
    background: "#e8f5e9",
    borderRadius: "4px",
    borderLeft: "4px solid #4caf50",
  },
  code: {
    display: "block",
    padding: "10px",
    background: "#f5f5f5",
    margin: "10px 0",
    wordBreak: "break-all",
  },
  copyBtn: {
    padding: "5px 10px",
    background: "#4caf50",
    color: "white",
    border: "none",
    borderRadius: "4px",
    cursor: "pointer",
  },
  table: {
    width: "100%",
    borderCollapse: "collapse",
    marginTop: "10px",
  },
  badgeSuccess: {
    padding: "2px 6px",
    background: "#d4edda",
    color: "#155724",
    borderRadius: "4px",
    fontSize: "0.85em",
  },
  badgePending: {
    padding: "2px 6px",
    background: "#fff3cd",
    color: "#856404",
    borderRadius: "4px",
    fontSize: "0.85em",
  },
};

export default AdminDashboard;
