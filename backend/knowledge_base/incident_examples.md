# Real-World Phishing Incident Examples

## Kenyan Phishing Incidents

### 1. M-Pesa Transaction Reversal Scam (2023)

**Attack Vector:** SMS + Phishing Link

**What Happened:**
Victims received SMS messages claiming to be from Safaricom M-Pesa:

```
"Dear Customer, we have detected an unauthorized M-Pesa transaction of KES 45,000 from your account. To reverse this transaction, click: http://mpesa-reverse.co.ke/verify?id=XX123"
```

**Phishing Indicators:**

- Generic greeting ("Dear Customer" instead of name)
- Fake urgency (unauthorized transaction)
- Suspicious domain (mpesa-reverse.co.ke, not safaricom.co.ke)
- Shortened/obfuscated URL
- No transaction reference number

**What Made It Successful:**

- Created panic (large amount)
- Targeted M-Pesa users (very common in Kenya)
- Professional-looking landing page
- Requested M-Pesa PIN "for verification"

**Actual Impact:**

- Over 2,000 victims reported
- Average loss: KES 15,000 per victim
- Credentials used for fraudulent transactions within hours

**Lessons Learned:**

- Safaricom NEVER sends transaction reversal links via SMS
- Always verify through official app or customer care (100)
- M-Pesa PINs should NEVER be entered on websites

---

### 2. KCB Bank Security Update Phishing (2022)

**Attack Vector:** Email Phishing (T1566.002)

**What Happened:**
KCB customers received professional emails:

```
From: security@kcb-online-banking.com
Subject: URGENT: KCB Internet Banking Security Update Required

Dear Valued Customer,

Due to recent security breaches, we require all customers to update
their Internet Banking credentials immediately.

Click here to update: https://kcb-online-banking.com/secure-update

Failure to update within 24 hours will result in account suspension.

KCB Bank Kenya Limited
```

**Phishing Indicators:**

- Domain mismatch (kcb-online-banking.com vs kcbgroup.com)
- Threatening language (account suspension)
- Urgent 24-hour deadline
- Generic greeting
- External link for credential update

**What Made It Successful:**

- Professional email formatting with KCB logo
- Realistic-looking landing page (cloned from real KCB site)
- SSL certificate (https://) gave false sense of security
- Targeted timing (sent during actual KCB system maintenance)

**Actual Impact:**

- 500+ customers compromised
- Fraudulent transfers totaling KES 12 million
- Some victims lost entire account balances

**Lessons Learned:**

- Banks NEVER ask for credentials via email
- Check actual domain, not just display name
- Type URLs directly instead of clicking links
- Call bank using number on official website/card

---

### 3. Payroll Department HR Phishing (2023)

**Attack Vector:** Spear Phishing (T1566.001)

**What Happened:**
HR departments at multiple Kenyan companies received emails:

```
From: finance@company-name.co.ke (spoofed)
Subject: URGENT: Employee Bank Details Update - Payroll Processing

Hi [HR Manager Name],

Please update the attached employee banking details before tomorrow's
payroll run. The Finance Director has approved these changes.

[Attached: Employee_Banking_Details.xlsx]

This is time-sensitive as payroll is processing tonight.

Thanks,
Finance Team
```

**Phishing Indicators:**

- Spoofed internal email address
- Urgent deadline (payroll processing)
- Unexpected attachment
- Request to bypass normal procedures
- No direct contact from Finance Director

**What Made It Successful:**

- Highly targeted (researched company structure)
- Realistic scenario (payroll updates are common)
- Time pressure (payroll deadline)
- Excel file appeared legitimate
- Sender email looked internal

**Actual Impact:**

- 15 companies affected
- Salaries redirected to fraudulent accounts
- Total losses: KES 8 million
- Employees didn't receive salaries on payday

**Lessons Learned:**

- Verify ALL banking changes via phone call
- Never process urgent requests without verification
- Scan attachments before opening
- Use dual approval for banking changes

---

### 4. NHIF Portal Update Scam (2023)

**Attack Vector:** Email + Fake Portal

**What Happened:**
Employees across Kenya received emails claiming to be from NHIF:

```
From: notifications@nhif-portal.co.ke
Subject: NHIF Member Portal Update - Action Required

Dear Member,

The NHIF member portal has been upgraded. All members must verify
their details to continue accessing services.

Update your details: https://nhif-portal.co.ke/member/update

Deadline: 7 days from receipt

National Hospital Insurance Fund
```

**Phishing Indicators:**

- Fake domain (nhif-portal.co.ke vs nhif.or.ke)
- Mass email to non-NHIF addresses
- Urgent deadline
- Request for personal information
- No member number referenced

**What Made It Successful:**

- Coincided with actual NHIF system changes
- Professional government-style formatting
- Collected comprehensive PII (ID numbers, phone, address)
- Looked like legitimate government communication

**Actual Impact:**

- 3,000+ victims submitted personal information
- Data used for identity theft and fraud
- SIM swap attacks using collected information
- Victims targeted for further scams

**Lessons Learned:**

- Government agencies use official .go.ke or .or.ke domains
- Verify through official channels before providing PII
- NHIF updates can be done in person at offices
- Be suspicious of unsolicited update requests

---

### 5. CEO Fraud / Business Email Compromise (2022)

**Attack Vector:** Email Impersonation (BEC)

**What Happened:**
Finance officer received email appearing to be from CEO:

```
From: CEO Name <ceo@company.co.ke> (spoofed)
Subject: Urgent Wire Transfer

[Finance Officer Name],

I'm in a meeting with potential investors and need you to process
an urgent wire transfer for the deal.

Amount: KES 2,500,000
Account: [Fraudulent account details]
Bank: Equity Bank

This is confidential and time-sensitive. Please process immediately
and confirm once done.

[CEO Name]
Sent from my iPhone
```

**Phishing Indicators:**

- Unusual request (CEO doesn't normally handle transfers)
- Urgency and confidentiality
- Request to bypass normal approval process
- "Sent from mobile" excuse for brevity
- No phone call or in-person verification

**What Made It Successful:**

- Spoofed email looked identical to CEO's real address
- Targeted research (knew finance officer's name)
- Exploited authority (CEO request)
- Time pressure prevented verification
- "Confidential" prevented asking others

**Actual Impact:**

- KES 2.5 million transferred to fraudulent account
- Funds withdrawn immediately
- Company unable to recover money
- Finance officer faced disciplinary action

**Lessons Learned:**

- ALWAYS verify large transfers via phone call
- Use known phone numbers, not ones in email
- No legitimate CEO will object to verification
- Implement dual approval for wire transfers
- "Urgent" is a red flag, not a reason to skip procedures

---

### 6. Fake Job Offer Phishing (2023)

**Attack Vector:** LinkedIn + Malicious Attachment

**What Happened:**
Job seekers received LinkedIn messages:

```
Hi [Name],

I came across your profile and think you'd be perfect for our
Senior [Job Title] position at [Well-known Company].

Salary: KES 250,000/month + benefits

Please review the attached job description and send your updated CV.

[Attached: Job_Description.pdf.exe]

Looking forward to hearing from you!

[Fake Recruiter Name]
HR Manager, [Company Name]
```

**Phishing Indicators:**

- Unsolicited job offer (too good to be true)
- Suspicious attachment (.pdf.exe double extension)
- No company email address (used LinkedIn messaging)
- Immediate request for personal documents
- No interview process mentioned

**What Made It Successful:**

- Targeted job seekers (desperate for opportunities)
- Used real company names
- Salary offer was attractive
- LinkedIn platform gave false legitimacy
- Attachment appeared to be PDF

**Actual Impact:**

- Malware installed on victims' computers
- Personal data stolen (CVs contain PII)
- Banking credentials harvested
- Victims' contacts targeted with same scam

**Lessons Learned:**

- Verify job offers through company's official careers page
- Be suspicious of unsolicited offers
- Scan attachments before opening
- Real recruiters use company email addresses
- If it seems too good to be true, it probably is

---

### 7. Fake Government Tender Scam (2023)

**Attack Vector:** Email + Malicious Document

**What Happened:**
Business owners received emails:

```
From: procurement@gov-tenders.co.ke
Subject: Invitation to Tender - Government of Kenya

Dear Supplier,

You have been pre-qualified for the following tender opportunity:

Project: Supply of IT Equipment to Government Ministries
Value: KES 50,000,000
Deadline: 14 days

Download tender documents: [Link to malicious file]

Submit your bid through the portal.

Government Procurement Office
```

**Phishing Indicators:**

- Fake government domain (gov-tenders.co.ke vs go.ke)
- Unsolicited pre-qualification
- Large tender value (attractive bait)
- External download link
- No official tender number

**What Made It Successful:**

- Targeted businesses seeking government contracts
- Professional government-style formatting
- Realistic tender amounts and timelines
- Document contained macros that installed malware
- Exploited desire for lucrative contracts

**Actual Impact:**

- 200+ businesses compromised
- Banking credentials stolen
- Business data exfiltrated
- Victims targeted for advance-fee fraud

**Lessons Learned:**

- Government tenders are published on official portals (tenders.go.ke)
- Verify tender numbers through official channels
- Unsolicited pre-qualification is suspicious
- Scan all tender documents before opening
- Government uses .go.ke domains exclusively

---

## Common Patterns Across Incidents

### Social Engineering Tactics

1. **Urgency**: "Act within 24 hours or account suspended"
2. **Authority**: Impersonating CEOs, government, banks
3. **Fear**: Threats of account closure, legal action
4. **Greed**: Too-good-to-be-true offers, job opportunities
5. **Trust**: Using familiar brands (M-Pesa, KCB, NHIF)

### Technical Indicators

1. **Domain Spoofing**: Similar but incorrect domains
2. **Email Spoofing**: Display name matches, email doesn't
3. **Malicious Attachments**: Double extensions, macros
4. **Fake URLs**: Shortened links, typosquatting
5. **Poor Security**: No HTTPS, invalid certificates

### Kenyan-Specific Targeting

1. **M-Pesa**: Most common payment method, widely targeted
2. **Mobile Banking**: KCB, Equity, Co-op Bank customers
3. **NHIF/NSSF**: Government services with large user base
4. **Payroll**: End-of-month timing for maximum impact
5. **Tenders**: Businesses seeking government contracts

---

## Prevention Checklist

**Before Clicking Any Link:**

- [ ] Verify sender email address (not just display name)
- [ ] Hover over link to see actual URL
- [ ] Check for domain misspellings
- [ ] Confirm HTTPS and valid certificate
- [ ] Ask: "Was I expecting this email?"

**Before Opening Attachments:**

- [ ] Verify sender through separate channel
- [ ] Check file extension (watch for double extensions)
- [ ] Scan with antivirus
- [ ] Ask: "Did I request this document?"

**Before Entering Credentials:**

- [ ] Verify you're on the official website
- [ ] Check URL matches expected domain
- [ ] Look for HTTPS and valid certificate
- [ ] Use password manager (detects fake sites)
- [ ] Ask: "Did I navigate here myself or click a link?"

**Before Processing Financial Requests:**

- [ ] Verify via phone call to known number
- [ ] Check internal directory for contact info
- [ ] Confirm with supervisor
- [ ] Use dual approval process
- [ ] Ask: "Does this follow normal procedures?"

**When In Doubt:**

- [ ] Report to IT security
- [ ] Don't click, open, or respond
- [ ] Verify through official channels
- [ ] Better safe than sorry
