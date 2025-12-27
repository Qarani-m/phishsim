# MITRE ATT&CK Phishing Techniques

## T1566.001: Spear Phishing Attachment

### Description

Adversaries send spear phishing emails with malicious attachments to gain access to victim systems. Attachments may contain malware or exploits that execute when opened.

### Common File Types

- Microsoft Office documents (.docx, .xlsx, .pptx) with macros
- PDF files with embedded exploits
- Archive files (.zip, .rar) containing executables
- Script files (.js, .vbs, .ps1)

### Detection Methods

- Unexpected attachments from unknown senders
- File extensions that don't match the icon
- Macros in documents from external sources
- Password-protected archives (to bypass scanning)
- Suspicious file names (invoice.pdf.exe)

### Real-World Example

In 2020, attackers targeted Kenyan businesses with fake "COVID-19 Relief Fund" documents. The Excel files contained macros that downloaded ransomware when enabled.

---

## T1566.002: Spear Phishing Link

### Description

Adversaries send emails containing malicious links that direct victims to credential harvesting sites or malware downloads. Links may appear legitimate through URL obfuscation.

### Common Tactics

- Shortened URLs (bit.ly, tinyurl) to hide destination
- Lookalike domains (paypa1.com, g00gle.com)
- Subdomain tricks (paypal.com.phishing-site.com)
- URL encoding to obfuscate malicious parameters
- Legitimate-looking landing pages (cloned login forms)

### Detection Methods

- Hover over links to reveal actual URL
- Check for HTTPS and valid certificates
- Look for domain misspellings
- Verify sender email matches the organization
- Be suspicious of urgent calls to action

### Kenyan Context Examples

- Fake M-Pesa links: "mpesa-verify.co.ke" instead of "safaricom.co.ke"
- KCB Bank phishing: "kcb-online-banking.com" instead of "kcbgroup.com"
- NHIF scams: "nhif-portal.co.ke" instead of "nhif.or.ke"

---

## T1566.003: Spear Phishing via Service

### Description

Adversaries use third-party services (social media, cloud storage, messaging apps) to send phishing messages, bypassing traditional email security.

### Common Platforms

- LinkedIn messages with malicious job offers
- WhatsApp messages with fake verification links
- Facebook Messenger scams
- Slack/Teams messages from compromised accounts
- Cloud storage share links (Google Drive, Dropbox)

### Detection Methods

- Unexpected messages from connections
- Requests to click external links
- Urgency or threats in messages
- Requests for credentials or personal info
- Poor grammar or unusual phrasing

### Kenyan Examples

- WhatsApp: "Your M-Pesa PIN has been reset. Click here to secure your account"
- LinkedIn: Fake job offers requiring credential submission
- Telegram: Fake government service announcements

---

## Defense Strategies

### Technical Controls

1. Email filtering and anti-phishing tools
2. URL reputation checking
3. Attachment sandboxing
4. Multi-factor authentication (MFA)
5. DMARC, SPF, DKIM email authentication

### User Training

1. Verify sender through official channels
2. Never click links in unexpected emails
3. Type URLs directly into browser
4. Report suspicious messages to IT
5. Use password managers (detect fake sites)

### Organizational Policies

1. IT never asks for passwords via email
2. All sensitive requests require verbal confirmation
3. Regular phishing simulation training
4. Clear reporting procedures
5. No punishment for reporting suspected phishing

---

## Indicators of Compromise (IOCs)

### Email Headers

- Mismatched "From" and "Reply-To" addresses
- External sender warnings bypassed
- SPF/DKIM failures
- Unusual sending times (3 AM)

### Content Patterns

- Generic greetings ("Dear Customer")
- Urgent deadlines (24 hours)
- Threats (account suspension)
- Too-good-to-be-true offers
- Requests for sensitive information

### Link Analysis

- Domain age (newly registered)
- No HTTPS or invalid certificate
- Redirects through multiple domains
- Parameters containing encoded data
- Hosting in suspicious countries
