/**
 * PhishSim Main App with Routing
 */

import React from "react";
import { Routes, Route } from "react-router-dom";
import AppHome from "./AppHome";
import FakeLoginPage from "./FakeLoginPage";
import TrainingChat from "./TrainingChat";
import ScoreDisplay from "./ScoreDisplay";
import AdminDashboard from "./AdminDashboard";
import "./App.css";

function App() {
  return (
    <Routes>
      <Route path="/" element={<AppHome />} />
      <Route path="/fake-login" element={<FakeLoginPage />} />
      <Route path="/training" element={<TrainingChat />} />
      <Route path="/score" element={<ScoreDisplay />} />
      <Route path="/admin" element={<AdminDashboard />} />
    </Routes>
  );
}

export default App;
