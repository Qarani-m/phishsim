"""
Malaysian-Context Email Templates for Phishing Simulations
"""

from typing import Dict, List
from datetime import datetime
import uuid

MALAYSIAN_TEMPLATES = {
    "tng_alert": {
        "name": "Touch 'n Go eWallet Transaction Alert",
        "difficulty": "medium",
        "phishing_type": "credential_harvesting",
        "sender_name": "Touch 'n Go eWallet",
        "sender_email": "alerts@tng-services.com.my",
        "subject": "Touch 'n Go eWallet Transaction Alert - Verify Now",
        "body_template": """Dear Customer,

We detected an unusual Touch 'n Go eWallet transaction of RM {amount} from your account.

Transaction Details:
- Amount: RM {amount}
- Recipient: {recipient}
- Time: {timestamp}
- Reference: {reference}

If this was not you, click here to reverse the transaction immediately:
{phishing_link}

This link will expire in 2 hours for security reasons.

Touch 'n Go Customer Care
eWallet Services
        """,
        "indicators": [
            "Generic greeting (Dear Customer)",
            "Suspicious domain (tng-services.com.my vs touchngo.com.my)",
            "Urgency (reverse immediately)",
            "External link for transaction reversal",
            "Touch 'n Go never sends reversal links via email"
        ],
        "target_role": "general",
        "mitre_technique": "T1566.002"
    },
    
    "maybank_security": {
        "name": "Maybank Security Update",
        "difficulty": "medium",
        "phishing_type": "credential_harvesting",
        "sender_name": "Maybank Security",
        "sender_email": "security@maybank-online.com.my",
        "subject": "URGENT: Maybank2u - Security Update Required",
        "body_template": """Dear Valued Customer,

Your Maybank2u Internet Banking session has expired due to our recent security upgrade.

To continue using our services, please update your security credentials immediately:

Update Now: {phishing_link}

Failure to update within 24 hours will result in temporary account suspension for your protection.

Important: This is a mandatory security requirement for all customers.

Thank you for banking with us.

Malayan Banking Berhad (Maybank)
Customer Security Team
        """,
        "indicators": [
            "Domain mismatch (maybank-online.com.my vs maybank2u.com.my)",
            "Threatening language (account suspension)",
            "Urgent 24-hour deadline",
            "Generic greeting",
            "Banks never ask for credentials via email"
        ],
        "target_role": "general",
        "mitre_technique": "T1566.002"
    },
    
    "payroll_hr": {
        "name": "Payroll Document Request",
        "difficulty": "hard",
        "phishing_type": "credential_harvesting",
        "sender_name": "Finance Department",
        "sender_email": "finance@{company_domain}",
        "subject": "URGENT: Payroll Document - Action Required",
        "body_template": """Hi {employee_name},

The Finance team needs you to verify your payroll details before processing this month's salaries.

Please download and complete the attached form:
{phishing_link}

This must be completed by COB today to ensure your salary is processed on time.

If you have any questions, please let me know.

Best regards,
Finance Department
        """,
        "indicators": [
            "Unexpected request from Finance",
            "Short deadline (COB today)",
            "External link instead of internal portal",
            "Role targeting (exploits payroll urgency)",
            "Spoofed internal email"
        ],
        "target_role": "hr",
        "mitre_technique": "T1566.002"
    },
    
    "public_bank": {
        "name": "Public Bank Account Verification",
        "difficulty": "easy",
        "phishing_type": "credential_harvesting",
        "sender_name": "Public Bank",
        "sender_email": "noreply@publicbank-verify.com",
        "subject": "Public Bank: Verify Your Account to Avoid Suspension",
        "body_template": """Dear Customer,

We have noticed unusual activity on your Public Bank account.

For your security, we need you to verify your account details immediately.

Verify Account: {phishing_link}

If you do not verify within 48 hours, your account will be temporarily suspended.

Account Number: ****{account_suffix}

Public Bank Berhad
Security Department
        """,
        "indicators": [
            "Fake domain (publicbank-verify.com vs pbebank.com)",
            "Threats of suspension",
            "Generic greeting",
            "Spelling errors possible",
            "Banks don't send verification links"
        ],
        "target_role": "general",
        "mitre_technique": "T1566.002"
    },
    
    "epf_update": {
        "name": "EPF (KWSP) Portal Update",
        "difficulty": "medium",
        "phishing_type": "data_collection",
        "sender_name": "EPF Member Services",
        "sender_email": "notifications@epf-portal.com.my",
        "subject": "KWSP i-Akaun Portal Update - Action Required",
        "body_template": """Dear Member,

The EPF (KWSP) i-Akaun portal has been upgraded to serve you better.

All members must verify their details to continue accessing services:

Update Your Details: {phishing_link}

Deadline: 7 days from receipt of this notice

Failure to update may result in service interruption.

Employees Provident Fund (KWSP)
Member Services Department
        """,
        "indicators": [
            "Fake domain (epf-portal.com.my vs kwsp.gov.my)",
            "Mass email approach",
            "Urgent deadline",
            "Request for personal information",
            "Government uses .gov.my domains"
        ],
        "target_role": "general",
        "mitre_technique": "T1566.002"
    },
    
    "ceo_fraud": {
        "name": "CEO Urgent Wire Transfer",
        "difficulty": "hard",
        "phishing_type": "business_email_compromise",
        "sender_name": "{ceo_name}",
        "sender_email": "ceo@{company_domain}",
        "subject": "Urgent Wire Transfer - Confidential",
        "body_template": """Hi {employee_name},

I'm currently in a meeting with potential investors and need you to process an urgent wire transfer for the deal.

Amount: RM {amount}
Account Details: {phishing_link}

This is highly confidential and time-sensitive. Please process immediately and confirm once done.

Do not discuss this with anyone else as it could jeopardize the deal.

Thanks,
{ceo_name}

Sent from my iPhone
        """,
        "indicators": [
            "Unusual request (CEO doesn't normally handle transfers)",
            "Urgency and confidentiality",
            "Request to bypass normal approval",
            "Mobile signature excuse",
            "No phone verification requested"
        ],
        "target_role": "finance",
        "mitre_technique": "T1566.002"
    },
    
    "maxis_verify": {
        "name": "Maxis Account Verification",
        "difficulty": "easy",
        "phishing_type": "credential_harvesting",
        "sender_name": "Maxis",
        "sender_email": "verify@maxis-account.com.my",
        "subject": "Maxis: Verify Your Account Details",
        "body_template": """Dear Maxis Customer,

We are updating our customer database and need you to verify your account information.

Click here to verify: {phishing_link}

This will only take 2 minutes.

Your account may be suspended if not verified within 3 days.

Thank you for choosing Maxis.

Maxis Customer Care
        """,
        "indicators": [
            "Wrong domain (maxis-account.com.my vs maxis.com.my)",
            "Unsolicited verification request",
            "Threat of suspension",
            "Generic greeting",
            "Maxis doesn't send such emails"
        ],
        "target_role": "general",
        "mitre_technique": "T1566.002"
    },
    
    "lhdn_tax": {
        "name": "LHDN Tax Compliance Notice",
        "difficulty": "medium",
        "phishing_type": "data_collection",
        "sender_name": "Lembaga Hasil Dalam Negeri Malaysia",
        "sender_email": "compliance@lhdn-tax.com.my",
        "subject": "LHDN: Tax Compliance Notice - Immediate Action Required",
        "body_template": """Dear Taxpayer,

Our records indicate outstanding tax compliance issues with your Income Tax Number: {tax_pin}

To avoid penalties and legal action, please update your tax information immediately:

Update Tax Details: {phishing_link}

Deadline: 5 working days
Penalty for non-compliance: RM 20,000 or 6 months imprisonment

Lembaga Hasil Dalam Negeri Malaysia (LHDN)
Compliance Department
        """,
        "indicators": [
            "Fake domain (lhdn-tax.com.my vs hasil.gov.my)",
            "Threatening legal action",
            "Government uses .gov.my domains",
            "Urgent deadline with penalties",
            "LHDN communicates through e-Filing portal"
        ],
        "target_role": "finance",
        "mitre_technique": "T1566.002"
    }
}


class EmailTemplateService:
    """Service for generating phishing email campaigns"""

    def __init__(self):
        self.templates = MALAYSIAN_TEMPLATES
    
    def get_template(self, template_name: str) -> Dict:
        """Get a specific template"""
        return self.templates.get(template_name)
    
    def list_templates(self) -> List[Dict]:
        """List all available templates"""
        return [
            {
                "id": key,
                "name": template["name"],
                "difficulty": template["difficulty"],
                "target_role": template["target_role"]
            }
            for key, template in self.templates.items()
        ]
    
    def generate_campaign(
        self,
        template_name: str,
        tracking_token: str,
        tracking_domain: str = "phishsim.co",
        **kwargs
    ) -> Dict:
        """Generate a campaign from template"""
        
        template = self.templates.get(template_name)
        if not template:
            raise ValueError(f"Template {template_name} not found")
        
        # Generate tracking link
        tracking_link = f"http://{tracking_domain}/track/{tracking_token}"
        
        # Fill in template variables
        body_vars = {
            "phishing_link": tracking_link,
            "amount": kwargs.get("amount", "1,500.00"),
            "recipient": kwargs.get("recipient", "012-345XXXX"),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "reference": f"TNG{uuid.uuid4().hex[:8].upper()}",
            "employee_name": kwargs.get("employee_name", "Team Member"),
            "company_domain": kwargs.get("company_domain", "company.com.my"),
            "ceo_name": kwargs.get("ceo_name", "CEO"),
            "account_suffix": kwargs.get("account_suffix", "1234"),
            "tax_pin": kwargs.get("tax_pin", "IG1234567890")
        }
        
        email_body = template["body_template"].format(**body_vars)
        
        # Generate campaign
        campaign = {
            "campaign_id": kwargs.get("campaign_id", str(uuid.uuid4())),
            "template_name": template_name,
            "name": template["name"],
            "difficulty": template["difficulty"],
            "phishing_type": template["phishing_type"],
            "email_subject": template["subject"],
            "email_body": email_body,
            "sender_name": template["sender_name"],
            "sender_email": template["sender_email"].format(**body_vars),
            "tracking_link": tracking_link,
            "tracking_token": tracking_token,
            "indicators": template["indicators"],
            "target_role": template["target_role"],
            "mitre_technique": template["mitre_technique"],
            "created_at": datetime.now().isoformat()
        }
        
        return campaign
    
    def get_templates_by_difficulty(self, difficulty: str) -> List[str]:
        """Get template names by difficulty"""
        return [
            key for key, template in self.templates.items()
            if template["difficulty"] == difficulty
        ]
    
    def get_templates_by_role(self, role: str) -> List[str]:
        """Get template names by target role"""
        return [
            key for key, template in self.templates.items()
            if template["target_role"] == role or template["target_role"] == "general"
        ]
