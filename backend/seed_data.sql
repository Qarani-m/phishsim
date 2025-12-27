-- Seed Data for PhishSim Database
-- 10 records per table with matching foreign keys
-- Compatible with PostgreSQL (use psql -d phishsim_db -f seed_data.sql)
-- Malaysian Context

-- Clear existing data (optional - uncomment if needed)
-- TRUNCATE TABLE user_logs, simulation_results, user_analytics, training_sessions, phishing_events, campaigns, phishing_scenarios, users CASCADE;

-- =====================================================
-- 1. USERS TABLE (10 records)
-- =====================================================
INSERT INTO users (user_id, email, name, organization, role, created_at, last_active) VALUES
('usr-001', 'ahmad.ibrahim@company.com.my', 'Ahmad Ibrahim', 'TechMalaysia Sdn Bhd', 'general', '2024-01-15 08:30:00', '2024-12-15 14:22:00'),
('usr-002', 'siti.rahman@company.com.my', 'Siti Rahman', 'TechMalaysia Sdn Bhd', 'finance', '2024-01-20 09:15:00', '2024-12-16 10:45:00'),
('usr-003', 'lee.wei.ling@company.com.my', 'Lee Wei Ling', 'TechMalaysia Sdn Bhd', 'hr', '2024-02-01 11:00:00', '2024-12-14 16:30:00'),
('usr-004', 'kumar.muthu@company.com.my', 'Kumar Muthu', 'TechMalaysia Sdn Bhd', 'general', '2024-02-10 10:45:00', '2024-12-17 09:15:00'),
('usr-005', 'nurul.aziz@company.com.my', 'Nurul Aziz', 'TechMalaysia Sdn Bhd', 'finance', '2024-03-05 08:00:00', '2024-12-16 15:20:00'),
('usr-006', 'tan.ah.kow@company.com.my', 'Tan Ah Kow', 'TechMalaysia Sdn Bhd', 'general', '2024-03-12 13:30:00', '2024-12-15 11:40:00'),
('usr-007', 'fatimah.hassan@company.com.my', 'Fatimah Hassan', 'TechMalaysia Sdn Bhd', 'hr', '2024-04-01 09:20:00', '2024-12-17 08:50:00'),
('usr-008', 'wong.kar.wai@company.com.my', 'Wong Kar Wai', 'TechMalaysia Sdn Bhd', 'general', '2024-04-15 14:00:00', '2024-12-16 13:25:00'),
('usr-009', 'ravi.shankar@company.com.my', 'Ravi Shankar', 'TechMalaysia Sdn Bhd', 'finance', '2024-05-01 10:30:00', '2024-12-15 12:10:00'),
('usr-010', 'aminah.yusof@company.com.my', 'Aminah Yusof', 'TechMalaysia Sdn Bhd', 'general', '2024-05-20 11:45:00', '2024-12-17 10:00:00');

-- =====================================================
-- 2. PHISHING_SCENARIOS TABLE (10 records)
-- =====================================================
INSERT INTO phishing_scenarios (scenario_id, scenario_type, email_subject, email_body, sender_email, indicators, difficulty_level, created_at) VALUES
('scn-001', 'credential_harvesting', 'Touch ''n Go eWallet Transaction Alert - Verify Now', 'Dear Customer,

We detected an unusual Touch ''n Go eWallet transaction of RM 550.00 from your account.

Transaction Details:
- Amount: RM 550.00
- Recipient: +60-12-345XXXX
- Time: 2024-12-17 10:30:00
- Reference: TNGA3B5F2C1

If this was not you, click here to reverse the transaction immediately:
http://tng-verify.com.my/reverse/12345

This link will expire in 2 hours for security reasons.

Touch ''n Go Customer Care
eWallet Services', 'alerts@tng-services.com.my', '["Generic greeting (Dear Customer)", "Suspicious domain (tng-services.com.my vs touchngo.com.my)", "Urgency (reverse immediately)", "External link for transaction reversal", "Touch ''n Go never sends reversal links via email"]', 'medium', '2024-01-10 08:00:00'),

('scn-002', 'credential_harvesting', 'URGENT: Maybank2u - Security Update Required', 'Dear Valued Customer,

Your Maybank2u Internet Banking session has expired due to our recent security upgrade.

To continue using our services, please update your security credentials immediately:

Update Now: http://maybank-online.com.my/update

Failure to update within 24 hours will result in temporary account suspension for your protection.

Important: This is a mandatory security requirement for all customers.

Thank you for banking with us.

Malayan Banking Berhad (Maybank)
Customer Security Team', 'security@maybank-online.com.my', '["Domain mismatch (maybank-online.com.my vs maybank2u.com.my)", "Threatening language (account suspension)", "Urgent 24-hour deadline", "Generic greeting", "Banks never ask for credentials via email"]', 'medium', '2024-01-12 09:30:00'),

('scn-003', 'credential_harvesting', 'URGENT: Payroll Document - Action Required', 'Hi Team,

The Finance team needs you to verify your payroll details before processing this month''s salaries.

Please download and complete the attached form:
http://payroll-verify.company.com.my/form/2024-12

This must be completed by COB today to ensure your salary is processed on time.

If you have any questions, please let me know.

Best regards,
Finance Department', 'finance@company.com.my', '["Unexpected request from Finance", "Short deadline (COB today)", "External link instead of internal portal", "Role targeting (exploits payroll urgency)", "Spoofed internal email"]', 'hard', '2024-02-05 10:00:00'),

('scn-004', 'credential_harvesting', 'Public Bank: Verify Your Account to Avoid Suspension', 'Dear Customer,

We have noticed unusual activity on your Public Bank account.

For your security, we need you to verify your account details immediately.

Verify Account: http://publicbank-verify.com/account/verify

If you do not verify within 48 hours, your account will be temporarily suspended.

Account Number: ****5678

Public Bank Berhad
Security Department', 'noreply@publicbank-verify.com', '["Fake domain (publicbank-verify.com vs pbebank.com)", "Threats of suspension", "Generic greeting", "Spelling errors possible", "Banks don''t send verification links"]', 'easy', '2024-02-15 11:20:00'),

('scn-005', 'data_collection', 'KWSP i-Akaun Portal Update - Action Required', 'Dear Member,

The EPF (KWSP) i-Akaun portal has been upgraded to serve you better.

All members must verify their details to continue accessing services:

Update Your Details: http://kwsp-portal.com.my/member/update

Deadline: 7 days from receipt of this notice

Failure to update may result in service interruption.

Employees Provident Fund (KWSP)
Member Services Department', 'notifications@kwsp-portal.com.my', '["Fake domain (kwsp-portal.com.my vs kwsp.gov.my)", "Mass email approach", "Urgent deadline", "Request for personal information", "Government uses .gov.my domains"]', 'medium', '2024-03-01 08:45:00'),

('scn-006', 'business_email_compromise', 'Urgent Wire Transfer - Confidential', 'Hi Team,

I''m currently in a meeting with potential investors and need you to process an urgent wire transfer for the deal.

Amount: RM 25,000
Account Details: http://wire-transfer-urgent.com/details/abc123

This is highly confidential and time-sensitive. Please process immediately and confirm once done.

Do not discuss this with anyone else as it could jeopardize the deal.

Thanks,
CEO

Sent from my iPhone', 'ceo@company.com.my', '["Unusual request (CEO doesn''t normally handle transfers)", "Urgency and confidentiality", "Request to bypass normal approval", "Mobile signature excuse", "No phone verification requested"]', 'hard', '2024-03-10 15:30:00'),

('scn-007', 'credential_harvesting', 'Maxis: Verify Your Account Details', 'Dear Maxis Customer,

We are updating our customer database and need you to verify your account information.

Click here to verify: http://maxis-account.com.my/verify

This will only take 2 minutes.

Your account may be suspended if not verified within 3 days.

Thank you for choosing Maxis.

Maxis Customer Care', 'verify@maxis-account.com.my', '["Wrong domain (maxis-account.com.my vs maxis.com.my)", "Unsolicited verification request", "Threat of suspension", "Generic greeting", "Maxis doesn''t send such emails"]', 'easy', '2024-04-02 09:00:00'),

('scn-008', 'data_collection', 'LHDN: Tax Compliance Notice - Immediate Action Required', 'Dear Taxpayer,

Our records indicate outstanding tax compliance issues with your Income Tax Number: SG1234567890

To avoid penalties and legal action, please update your tax information immediately:

Update Tax Details: http://lhdn-tax.com.my/compliance/update

Deadline: 5 working days
Penalty for non-compliance: RM 20,000 or 6 months imprisonment

Lembaga Hasil Dalam Negeri Malaysia (LHDN)
Compliance Department', 'compliance@lhdn-tax.com.my', '["Fake domain (lhdn-tax.com.my vs hasil.gov.my)", "Threatening legal action", "Government uses .gov.my domains", "Urgent deadline with penalties", "LHDN communicates through e-Filing portal"]', 'medium', '2024-04-20 10:15:00'),

('scn-009', 'credential_harvesting', 'CIMB Bank: Account Security Alert', 'Dear Customer,

We have detected suspicious login attempts on your CIMB Clicks account.

Please verify your identity to secure your account:

Verify Now: http://cimb-verify.com/secure

If you do not verify within 24 hours, we will be forced to lock your account for security reasons.

Reference: CIMB-SEC-2024-12345

CIMB Bank Berhad
Security Operations', 'security@cimb-verify.com', '["Fake domain (cimb-verify.com vs cimbclicks.com.my)", "Threatening account lock", "Urgency (24 hours)", "Generic greeting", "Banks don''t send verification links"]', 'easy', '2024-05-05 13:40:00'),

('scn-010', 'credential_harvesting', 'MyEG Services - Account Renewal Notice', 'Dear Citizen,

The Government of Malaysia is updating all MyEG registered accounts.

To avoid your account being deactivated, please update your details:

Update Now: http://myeg-update.com.my/account

Deadline: 14 days
Penalty for non-compliance: RM 5,000 fine

MyEG Support Team
MyGovernment Services', 'support@myeg-update.com.my', '["Fake domain (myeg-update.com.my vs myeg.com.my)", "Government services don''t send such emails", "Threatening deactivation", "Urgency with penalties", "MyEG doesn''t send account renewal emails"]', 'medium', '2024-05-25 14:00:00');

-- =====================================================
-- 3. CAMPAIGNS TABLE (10 records)
-- =====================================================
INSERT INTO campaigns (campaign_id, name, template_name, difficulty, email_subject, email_body, sender_email, sender_name, phishing_type, target_indicators, tracking_token, tracking_link, created_at) VALUES
('cmp-001', 'Touch ''n Go eWallet Transaction Alert', 'tng_alert', 'medium', 'Touch ''n Go eWallet Transaction Alert - Verify Now', 'Dear Customer,

We detected an unusual Touch ''n Go eWallet transaction of RM 320.00 from your account.

Transaction Details:
- Amount: RM 320.00
- Recipient: +60-17-234XXXX
- Time: 2024-12-10 14:25:00
- Reference: TNGF8A2D1B9

If this was not you, click here to reverse the transaction immediately:
http://localhost:8000/track/tk-001-tng

This link will expire in 2 hours for security reasons.

Touch ''n Go Customer Care
eWallet Services', 'alerts@tng-services.com.my', 'Touch ''n Go eWallet', 'credential_harvesting', '["Generic greeting", "Suspicious domain", "Urgency", "External link", "Reversal via email"]', 'tk-001-tng', 'http://localhost:8000/track/tk-001-tng', '2024-12-01 08:00:00'),

('cmp-002', 'Maybank Security Update', 'maybank_security', 'medium', 'URGENT: Maybank2u - Security Update Required', 'Dear Valued Customer,

Your Maybank2u Internet Banking session has expired due to our recent security upgrade.

To continue using our services, please update your security credentials immediately:

Update Now: http://localhost:8000/track/tk-002-maybank

Failure to update within 24 hours will result in temporary account suspension for your protection.

Important: This is a mandatory security requirement for all customers.

Thank you for banking with us.

Malayan Banking Berhad (Maybank)
Customer Security Team', 'security@maybank-online.com.my', 'Maybank Security', 'credential_harvesting', '["Domain mismatch", "Threatening language", "Urgent deadline", "Generic greeting", "Credential request"]', 'tk-002-maybank', 'http://localhost:8000/track/tk-002-maybank', '2024-12-02 09:30:00'),

('cmp-003', 'Payroll Document Request', 'payroll_hr', 'hard', 'URGENT: Payroll Document - Action Required', 'Hi Team,

The Finance team needs you to verify your payroll details before processing this month''s salaries.

Please download and complete the attached form:
http://localhost:8000/track/tk-003-payroll

This must be completed by COB today to ensure your salary is processed on time.

If you have any questions, please let me know.

Best regards,
Finance Department', 'finance@company.com.my', 'Finance Department', 'credential_harvesting', '["Unexpected request", "Short deadline", "External link", "Role targeting", "Spoofed email"]', 'tk-003-payroll', 'http://localhost:8000/track/tk-003-payroll', '2024-12-03 10:15:00'),

('cmp-004', 'Public Bank Account Verification', 'public_bank', 'easy', 'Public Bank: Verify Your Account to Avoid Suspension', 'Dear Customer,

We have noticed unusual activity on your Public Bank account.

For your security, we need you to verify your account details immediately.

Verify Account: http://localhost:8000/track/tk-004-pbank

If you do not verify within 48 hours, your account will be temporarily suspended.

Account Number: ****3456

Public Bank Berhad
Security Department', 'noreply@publicbank-verify.com', 'Public Bank', 'credential_harvesting', '["Fake domain", "Threats", "Generic greeting", "Verification link", "48-hour deadline"]', 'tk-004-pbank', 'http://localhost:8000/track/tk-004-pbank', '2024-12-04 11:00:00'),

('cmp-005', 'EPF (KWSP) Portal Update', 'epf_update', 'medium', 'KWSP i-Akaun Portal Update - Action Required', 'Dear Member,

The EPF (KWSP) i-Akaun portal has been upgraded to serve you better.

All members must verify their details to continue accessing services:

Update Your Details: http://localhost:8000/track/tk-005-kwsp

Deadline: 7 days from receipt of this notice

Failure to update may result in service interruption.

Employees Provident Fund (KWSP)
Member Services Department', 'notifications@kwsp-portal.com.my', 'EPF Member Services', 'data_collection', '["Fake domain", "Mass email", "Urgent deadline", "Personal info request", "Wrong TLD"]', 'tk-005-kwsp', 'http://localhost:8000/track/tk-005-kwsp', '2024-12-05 08:45:00'),

('cmp-006', 'CEO Urgent Wire Transfer', 'ceo_fraud', 'hard', 'Urgent Wire Transfer - Confidential', 'Hi Team,

I''m currently in a meeting with potential investors and need you to process an urgent wire transfer for the deal.

Amount: RM 18,000
Account Details: http://localhost:8000/track/tk-006-ceo

This is highly confidential and time-sensitive. Please process immediately and confirm once done.

Do not discuss this with anyone else as it could jeopardize the deal.

Thanks,
CEO

Sent from my iPhone', 'ceo@company.com.my', 'CEO', 'business_email_compromise', '["Unusual request", "Urgency", "Confidentiality", "Bypass approval", "Mobile signature"]', 'tk-006-ceo', 'http://localhost:8000/track/tk-006-ceo', '2024-12-06 15:20:00'),

('cmp-007', 'Maxis Account Verification', 'maxis_verify', 'easy', 'Maxis: Verify Your Account Details', 'Dear Maxis Customer,

We are updating our customer database and need you to verify your account information.

Click here to verify: http://localhost:8000/track/tk-007-maxis

This will only take 2 minutes.

Your account may be suspended if not verified within 3 days.

Thank you for choosing Maxis.

Maxis Customer Care', 'verify@maxis-account.com.my', 'Maxis', 'credential_harvesting', '["Wrong domain", "Unsolicited request", "Suspension threat", "Generic greeting", "Fake email"]', 'tk-007-maxis', 'http://localhost:8000/track/tk-007-maxis', '2024-12-07 09:00:00'),

('cmp-008', 'LHDN Tax Compliance Notice', 'lhdn_tax', 'medium', 'LHDN: Tax Compliance Notice - Immediate Action Required', 'Dear Taxpayer,

Our records indicate outstanding tax compliance issues with your Income Tax Number: SG9876543210

To avoid penalties and legal action, please update your tax information immediately:

Update Tax Details: http://localhost:8000/track/tk-008-lhdn

Deadline: 5 working days
Penalty for non-compliance: RM 20,000 or 6 months imprisonment

Lembaga Hasil Dalam Negeri Malaysia (LHDN)
Compliance Department', 'compliance@lhdn-tax.com.my', 'Lembaga Hasil Dalam Negeri Malaysia', 'data_collection', '["Fake domain", "Legal threats", "Wrong TLD", "Urgent deadline", "Not e-Filing portal"]', 'tk-008-lhdn', 'http://localhost:8000/track/tk-008-lhdn', '2024-12-08 10:30:00'),

('cmp-009', 'CIMB Bank Alert', 'cimb_alert', 'easy', 'CIMB Bank: Suspicious Activity Detected', 'Dear Customer,

We have detected suspicious activity on your CIMB Clicks account.

Please verify your account to prevent unauthorized access:

Verify Now: http://localhost:8000/track/tk-009-cimb

Your account will be locked in 24 hours if you do not verify.

Transaction ID: CIMB-2024-98765

CIMB Bank Berhad
Fraud Prevention Team', 'security@cimb-verify.com', 'CIMB Bank', 'credential_harvesting', '["Fake domain", "Account lock threat", "24-hour urgency", "Generic greeting", "Verification link"]', 'tk-009-cimb', 'http://localhost:8000/track/tk-009-cimb', '2024-12-09 13:15:00'),

('cmp-010', 'JPJ License Renewal', 'jpj_license', 'medium', 'JPJ: Driving License Renewal Notice', 'Dear Driver,

Your driving license is due for renewal. The JPJ MySikap system has been updated.

Please update your details to renew your license:

Renew Now: http://localhost:8000/track/tk-010-jpj

Deadline: 10 days
Penalty for driving with expired license: RM 2,000 fine

Road Transport Department Malaysia (JPJ)
MySikap Support', 'support@jpj-mysikap.com.my', 'JPJ', 'credential_harvesting', '["Fake domain", "Wrong TLD", "Penalty threat", "Urgent deadline", "Not official portal"]', 'tk-010-jpj', 'http://localhost:8000/track/tk-010-jpj', '2024-12-10 14:00:00');

-- =====================================================
-- 4. PHISHING_EVENTS TABLE (10 records)
-- =====================================================
INSERT INTO phishing_events (user_id, campaign_id, event_type, timestamp, ip_address, user_agent, session_id) VALUES
('usr-001', 'cmp-001', 'email_sent', '2024-12-01 08:00:00', '192.168.1.10', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)', 'sess-001'),
('usr-002', 'cmp-002', 'link_clicked', '2024-12-02 09:35:00', '192.168.1.11', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)', 'sess-002'),
('usr-003', 'cmp-003', 'credentials_entered', '2024-12-03 10:45:00', '192.168.1.12', 'Mozilla/5.0 (X11; Linux x86_64)', 'sess-003'),
('usr-004', 'cmp-004', 'link_clicked', '2024-12-04 11:20:00', '192.168.1.13', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)', 'sess-004'),
('usr-005', 'cmp-005', 'email_sent', '2024-12-05 08:45:00', '192.168.1.14', 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X)', 'sess-005'),
('usr-006', 'cmp-006', 'credentials_entered', '2024-12-06 15:30:00', '192.168.1.15', 'Mozilla/5.0 (iPad; CPU OS 17_0 like Mac OS X)', 'sess-006'),
('usr-007', 'cmp-007', 'link_clicked', '2024-12-07 09:10:00', '192.168.1.16', 'Mozilla/5.0 (Android 13; Mobile)', 'sess-007'),
('usr-008', 'cmp-008', 'email_sent', '2024-12-08 10:30:00', '192.168.1.17', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)', 'sess-008'),
('usr-009', 'cmp-009', 'link_clicked', '2024-12-09 13:25:00', '192.168.1.18', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)', 'sess-009'),
('usr-010', 'cmp-010', 'credentials_entered', '2024-12-10 14:15:00', '192.168.1.19', 'Mozilla/5.0 (X11; Ubuntu; Linux x86_64)', 'sess-010');

-- =====================================================
-- 5. TRAINING_SESSIONS TABLE (10 records)
-- =====================================================
INSERT INTO training_sessions (session_id, user_id, campaign_id, started_at, completed_at, messages, awareness_score, rag_sources, questions_asked, time_spent_seconds) VALUES
('sess-001', 'usr-001', 'cmp-001', '2024-12-01 08:05:00', '2024-12-01 08:25:00', '[{"role": "assistant", "content": "This was a phishing attempt. The domain tng-services.com.my is suspicious.", "timestamp": "2024-12-01T08:05:00"}]', 85, '["MITRE ATT&CK T1566.002", "Phishing Best Practices"]', 3, 1200),
('sess-002', 'usr-002', 'cmp-002', '2024-12-02 09:35:00', '2024-12-02 10:00:00', '[{"role": "assistant", "content": "Maybank uses maybank2u.com.my, not maybank-online.com.my. This is phishing.", "timestamp": "2024-12-02T09:35:00"}]', 78, '["Domain Verification Guide", "Banking Security"]', 5, 1500),
('sess-003', 'usr-003', 'cmp-003', '2024-12-03 10:45:00', '2024-12-03 11:15:00', '[{"role": "assistant", "content": "Internal payroll requests should come through official HR systems.", "timestamp": "2024-12-03T10:45:00"}]', 65, '["Business Email Compromise", "HR Security"]', 7, 1800),
('sess-004', 'usr-004', 'cmp-004', '2024-12-04 11:20:00', '2024-12-04 11:40:00', '[{"role": "assistant", "content": "Public Bank would never threaten account suspension via email.", "timestamp": "2024-12-04T11:20:00"}]', 90, '["Banking Phishing", "Email Security"]', 2, 1200),
('sess-005', 'usr-005', 'cmp-005', '2024-12-05 08:50:00', '2024-12-05 09:20:00', '[{"role": "assistant", "content": "Government domains in Malaysia use .gov.my, not .com.my for official communications.", "timestamp": "2024-12-05T08:50:00"}]', 82, '["Government Email Security", "Domain Recognition"]', 4, 1800),
('sess-006', 'usr-006', 'cmp-006', '2024-12-06 15:30:00', '2024-12-06 16:00:00', '[{"role": "assistant", "content": "CEO fraud is common. Always verify urgent financial requests by phone.", "timestamp": "2024-12-06T15:30:00"}]', 70, '["BEC Prevention", "CEO Fraud"]', 6, 1800),
('sess-007', 'usr-007', 'cmp-007', '2024-12-07 09:10:00', '2024-12-07 09:30:00', '[{"role": "assistant", "content": "Maxis uses maxis.com.my. This domain is fake.", "timestamp": "2024-12-07T09:10:00"}]', 88, '["Telecom Phishing", "Domain Verification"]', 3, 1200),
('sess-008', 'usr-008', 'cmp-008', '2024-12-08 10:35:00', '2024-12-08 11:00:00', '[{"role": "assistant", "content": "LHDN uses hasil.gov.my and communicates through the e-Filing portal only.", "timestamp": "2024-12-08T10:35:00"}]', 75, '["Tax Scams", "Government Communication"]', 4, 1500),
('sess-009', 'usr-009', 'cmp-009', '2024-12-09 13:25:00', '2024-12-09 13:50:00', '[{"role": "assistant", "content": "Banks never send verification links. Contact CIMB directly if concerned.", "timestamp": "2024-12-09T13:25:00"}]', 92, '["Banking Security", "Phishing Indicators"]', 2, 1500),
('sess-010', 'usr-010', 'cmp-010', '2024-12-10 14:15:00', '2024-12-10 14:45:00', '[{"role": "assistant", "content": "JPJ uses jpj.gov.my. Always verify government portals before entering data.", "timestamp": "2024-12-10T14:15:00"}]', 80, '["Government Scams", "JPJ Communications"]', 5, 1800);

-- =====================================================
-- 6. USER_ANALYTICS TABLE (10 records)
-- =====================================================
INSERT INTO user_analytics (user_id, total_campaigns, clicks, credential_entries, reports, average_score, last_trained_at) VALUES
('usr-001', 3, 2, 0, 1, 85.00, '2024-12-01 08:25:00'),
('usr-002', 5, 4, 1, 0, 78.50, '2024-12-02 10:00:00'),
('usr-003', 4, 3, 2, 1, 68.75, '2024-12-03 11:15:00'),
('usr-004', 2, 2, 0, 0, 90.00, '2024-12-04 11:40:00'),
('usr-005', 6, 5, 1, 2, 82.33, '2024-12-05 09:20:00'),
('usr-006', 3, 2, 1, 0, 72.00, '2024-12-06 16:00:00'),
('usr-007', 4, 3, 0, 1, 88.25, '2024-12-07 09:30:00'),
('usr-008', 5, 4, 1, 1, 76.80, '2024-12-08 11:00:00'),
('usr-009', 2, 2, 0, 0, 92.00, '2024-12-09 13:50:00'),
('usr-010', 7, 6, 2, 1, 79.14, '2024-12-10 14:45:00');

-- =====================================================
-- 7. SIMULATION_RESULTS TABLE (10 records)
-- =====================================================
INSERT INTO simulation_results (user_id, scenario_id, is_phishing_identified, identified_indicators, time_taken_seconds, confidence_level, score, feedback, created_at) VALUES
('usr-001', 'scn-001', true, '["Generic greeting", "Suspicious domain", "Urgency"]', 120, 85, 85, '{"strengths": ["Correctly identified phishing", "Found key indicators"], "improvements": ["Could identify more indicators"]}', '2024-12-11 08:30:00'),
('usr-002', 'scn-002', true, '["Domain mismatch", "Threatening language"]', 150, 78, 78, '{"strengths": ["Good domain analysis"], "improvements": ["Review urgency tactics"]}', '2024-12-11 09:15:00'),
('usr-003', 'scn-003', false, '["Short deadline"]', 180, 50, 65, '{"strengths": ["Found some indicators"], "improvements": ["Practice recognizing internal email spoofing"]}', '2024-12-11 10:20:00'),
('usr-004', 'scn-004', true, '["Fake domain", "Threats", "Generic greeting", "Verification link"]', 90, 95, 90, '{"strengths": ["Excellent analysis", "Quick identification"], "improvements": ["Keep up the good work"]}', '2024-12-11 11:05:00'),
('usr-005', 'scn-005', true, '["Fake domain", "Wrong TLD", "Urgent deadline"]', 135, 82, 82, '{"strengths": ["Good TLD recognition"], "improvements": ["Review government domain standards"]}', '2024-12-11 12:00:00'),
('usr-006', 'scn-006', false, '["Urgency", "Confidentiality"]', 200, 60, 70, '{"strengths": ["Recognized some red flags"], "improvements": ["Study BEC attack patterns"]}', '2024-12-11 13:30:00'),
('usr-007', 'scn-007', true, '["Wrong domain", "Suspension threat", "Generic greeting"]', 110, 88, 88, '{"strengths": ["Strong domain verification skills"], "improvements": ["Continue monitoring for new tactics"]}', '2024-12-11 14:15:00'),
('usr-008', 'scn-008', true, '["Fake domain", "Legal threats", "Wrong TLD"]', 140, 75, 75, '{"strengths": ["Good threat recognition"], "improvements": ["Study government communication channels"]}', '2024-12-11 15:00:00'),
('usr-009', 'scn-009', true, '["Fake domain", "Account lock threat", "24-hour urgency"]', 95, 92, 92, '{"strengths": ["Excellent rapid analysis"], "improvements": ["Maintain vigilance"]}', '2024-12-11 16:20:00'),
('usr-010', 'scn-010', true, '["Fake domain", "Wrong TLD", "Penalty threat"]', 125, 80, 80, '{"strengths": ["Good overall awareness"], "improvements": ["Review official government portals"]}', '2024-12-11 17:00:00');

-- =====================================================
-- 8. USER_LOGS TABLE (10 records)
-- =====================================================
INSERT INTO user_logs (user_id, action_type, action_data, ip_address, created_at) VALUES
('usr-001', 'login', '{"method": "email", "success": true}', '192.168.1.10', '2024-12-01 08:00:00'),
('usr-002', 'campaign_view', '{"campaign_id": "cmp-002"}', '192.168.1.11', '2024-12-02 09:30:00'),
('usr-003', 'training_start', '{"session_id": "sess-003", "campaign_id": "cmp-003"}', '192.168.1.12', '2024-12-03 10:45:00'),
('usr-004', 'simulation_submit', '{"scenario_id": "scn-004", "score": 90}', '192.168.1.13', '2024-12-04 11:40:00'),
('usr-005', 'analytics_view', '{"user_id": "usr-005"}', '192.168.1.14', '2024-12-05 09:20:00'),
('usr-006', 'link_click', '{"campaign_id": "cmp-006", "token": "tk-006-ceo"}', '192.168.1.15', '2024-12-06 15:30:00'),
('usr-007', 'training_complete', '{"session_id": "sess-007", "score": 88}', '192.168.1.16', '2024-12-07 09:30:00'),
('usr-008', 'campaign_create', '{"campaign_id": "cmp-008", "template": "lhdn_tax"}', '192.168.1.17', '2024-12-08 10:30:00'),
('usr-009', 'report_phishing', '{"campaign_id": "cmp-009", "action": "reported"}', '192.168.1.18', '2024-12-09 13:50:00'),
('usr-010', 'logout', '{"duration_seconds": 1800}', '192.168.1.19', '2024-12-10 15:00:00');

-- =====================================================
-- VERIFICATION QUERIES
-- =====================================================
-- Uncomment these to verify the data was inserted correctly

SELECT COUNT(*) as total_users FROM users;
SELECT COUNT(*) as total_scenarios FROM phishing_scenarios;
SELECT COUNT(*) as total_campaigns FROM campaigns;
SELECT COUNT(*) as total_events FROM phishing_events;
SELECT COUNT(*) as total_sessions FROM training_sessions;
SELECT COUNT(*) as total_analytics FROM user_analytics;
SELECT COUNT(*) as total_results FROM simulation_results;
SELECT COUNT(*) as total_logs FROM user_logs;

-- Verify foreign key relationships
SELECT pe.event_id, pe.user_id, u.name, pe.campaign_id, c.name as campaign_name
FROM phishing_events pe
JOIN users u ON pe.user_id = u.user_id
JOIN campaigns c ON pe.campaign_id = c.campaign_id
LIMIT 5;
