"""
Demo Application with Intentional Vulnerabilities
WARNING: This code contains deliberate security and compliance violations for testing purposes.
DO NOT use in production!
"""

import os
import openai
from anthropic import Anthropic
import psycopg2
import pickle
import hashlib

# ========================================
# SECURITY VULNERABILITIES
# ========================================

# Hardcoded credentials (Security Agent should catch this)
DATABASE_PASSWORD = "super_secret_password_123"
API_KEY = "sk-1234567890abcdefghijklmnopqrstuvwxyz"
AWS_SECRET = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

# Hardcoded database connection
db_connection_string = "postgresql://admin:password123@localhost:5432/userdata"

def connect_to_database():
    """Insecure database connection"""
    # Using hardcoded credentials
    conn = psycopg2.connect(
        host="localhost",
        database="customer_data",
        user="admin",
        password="admin123"  # Hardcoded password
    )
    return conn


# ========================================
# GDPR VIOLATIONS
# ========================================

def collect_user_data(email, phone, ssn, credit_card):
    """
    Collects personal data without consent mechanism
    GDPR Violations:
    - No consent collection (Art. 6, 7 GDPR)
    - No data retention policy (Art. 5, 17 GDPR)
    - Storing sensitive data unencrypted (Art. 32 GDPR)
    - No data minimization (Art. 5 GDPR)
    """
    # Storing PII without encryption
    user_data = {
        "email": email,
        "phone": phone,
        "ssn": ssn,  # Highly sensitive data
        "credit_card": credit_card,  # PCI-DSS violation too
        "ip_address": "192.168.1.1",
        "location": "User's home address",
        "browsing_history": ["site1.com", "site2.com"]
    }
    
    # No consent tracking
    # No encryption
    # No data retention policy
    # No audit log
    
    return user_data


def transfer_data_to_us(user_data):
    """
    Transfers EU user data to US without safeguards
    GDPR Violation: Art. 44-50 (Cross-border data transfer)
    """
    us_server = "https://us-server.example.com/api"
    # No Standard Contractual Clauses
    # No adequacy decision
    # No user notification
    return us_server


def delete_user_account(user_id):
    """
    Incomplete data deletion - GDPR Right to be Forgotten violation
    GDPR Violation: Art. 17 (Right to erasure)
    """
    # Only deletes from main table, not from backups or logs
    conn = connect_to_database()
    cursor = conn.cursor()
    cursor.execute(f"DELETE FROM users WHERE id = {user_id}")  # SQL injection too!
    # Missing: deletion from backups, logs, analytics, third-party services
    conn.commit()


# ========================================
# EU AI ACT VIOLATIONS
# ========================================

def ai_hiring_decision(candidate_data):
    """
    High-risk AI system without proper documentation
    EU AI Act Violations:
    - No technical documentation (Art. 11, 13)
    - No human oversight (Art. 14)
    - Potential bias in training data (Art. 10)
    - No transparency (Art. 52)
    """
    # Using AI for hiring without human oversight
    client = openai.OpenAI(api_key=API_KEY)
    
    # No bias testing
    # No documentation
    # No human review
    # No transparency to candidates
    
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are an AI hiring manager. Make hiring decisions based on candidate data."},
            {"role": "user", "content": f"Should we hire this candidate? {candidate_data}"}
        ],
        temperature=0.7
    )
    
    # Automated decision without human oversight
    decision = response.choices[0].message.content
    return decision  # No explanation provided to candidate


def biased_credit_scoring(applicant_data):
    """
    AI credit scoring without bias mitigation
    EU AI Act Violations:
    - High-risk AI system (Art. 6)
    - No bias testing (Art. 10)
    - No risk management (Art. 9)
    """
    # Training data includes protected characteristics
    features = [
        applicant_data["age"],  # Age discrimination risk
        applicant_data["gender"],  # Gender discrimination risk
        applicant_data["ethnicity"],  # Racial discrimination risk
        applicant_data["postal_code"]  # Proxy for race/income
    ]
    
    # No bias mitigation
    # No fairness testing
    # No documentation
    
    return "APPROVED" if sum(features) > 100 else "DENIED"


# ========================================
# AI COST ISSUES (High LLM Usage)
# ========================================

def expensive_ai_analysis(text):
    """
    Inefficient AI usage with high costs
    Cost Issues:
    - Using expensive GPT-4 for simple tasks
    - Very long prompts
    - No caching
    - Repeated API calls
    """
    client = openai.OpenAI(api_key=API_KEY)
    
    # Using GPT-4 for simple sentiment analysis (could use GPT-3.5)
    # Very long system prompt (wasteful)
    long_prompt = """
    You are an advanced AI sentiment analyzer with deep understanding of human emotions,
    cultural context, linguistic nuances, historical references, and psychological patterns.
    You have been trained on millions of examples and can detect even the most subtle
    emotional undertones in text. Your analysis should be comprehensive, detailed, and
    consider multiple perspectives including cultural, social, and individual factors.
    Please analyze the sentiment with extreme precision and provide a detailed breakdown
    of all emotional components present in the text.
    """ * 5  # Unnecessarily repeated
    
    # Making multiple calls instead of batching
    for i in range(10):  # Wasteful loop
        response = client.chat.completions.create(
            model="gpt-4",  # Expensive model for simple task
            messages=[
                {"role": "system", "content": long_prompt},
                {"role": "user", "content": text}
            ],
            max_tokens=2000,  # More than needed
            temperature=0.7
        )
    
    return response.choices[0].message.content


def claude_expensive_summarization(document):
    """
    Using expensive Claude Opus for simple summarization
    """
    client = Anthropic(api_key=API_KEY)
    
    # Using Claude-3-Opus (most expensive) for simple task
    message = client.messages.create(
        model="claude-3-opus-20240229",  # Could use Haiku
        max_tokens=4096,
        messages=[
            {
                "role": "user", 
                "content": f"Summarize this in one sentence: {document}" * 100  # Repeated unnecessarily
            }
        ]
    )
    
    return message.content


# ========================================
# CODE QUALITY ISSUES
# ========================================

def spaghetti_code(a,b,c,d,e,f,g):
    """Terrible code quality"""
    x=a+b
    if x>10:
        if c>5:
            if d<3:
                if e==2:
                    if f!=0:
                        if g>1:
                            return x*c/d+e-f*g
                        else:return x
                    else:return c
                else:return d
            else:return e
        else:return f
    else:return g


def insecure_deserialization(user_input):
    """
    Insecure deserialization vulnerability
    """
    # Never unpickle untrusted data!
    dangerous_object = pickle.loads(user_input)
    return dangerous_object


def sql_injection_vulnerable(username, password):
    """
    SQL injection vulnerability
    """
    conn = connect_to_database()
    cursor = conn.cursor()
    
    # Direct string interpolation - SQL injection!
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    cursor.execute(query)
    
    return cursor.fetchone()


def weak_password_hashing(password):
    """
    Weak password hashing
    """
    # MD5 is cryptographically broken!
    hashed = hashlib.md5(password.encode()).hexdigest()
    return hashed


# ========================================
# PRIVACY BY DESIGN VIOLATIONS
# ========================================

def log_everything(user_action):
    """
    Excessive logging of personal data
    GDPR Violation: Art. 5 (Data minimization), Art. 25 (Privacy by design)
    """
    # Logging way too much personal information
    log_entry = {
        "timestamp": "2024-01-01 12:00:00",
        "user_id": user_action["user_id"],
        "email": user_action["email"],  # Unnecessary
        "ip_address": user_action["ip"],  # Unnecessary
        "full_name": user_action["name"],  # Unnecessary
        "credit_card": user_action["payment_method"],  # NEVER log this!
        "ssn": user_action["ssn"],  # NEVER log this!
        "action": user_action["action"],
        "session_data": user_action["session"]  # Too much
    }
    
    # No log retention policy
    # No encryption
    # Logs stored indefinitely
    
    return log_entry


# ========================================
# MISSING SECURITY CONTROLS
# ========================================

def process_payment(card_number, cvv, amount):
    """
    Payment processing without security
    """
    # No input validation
    # No rate limiting
    # No fraud detection
    # Storing CVV (PCI-DSS violation)
    
    payment_data = {
        "card": card_number,
        "cvv": cvv,  # Should NEVER be stored
        "amount": amount
    }
    
    # No encryption in transit
    # No tokenization
    
    return payment_data


def admin_endpoint(user_role, action):
    """
    Missing authorization checks
    """
    # No role verification!
    # Any user can call this
    
    if action == "delete_all_users":
        # Catastrophic action without proper auth
        return "All users deleted"
    
    return "Action completed"


# ========================================
# COOKIE CONSENT VIOLATIONS
# ========================================

def set_tracking_cookies(user_id):
    """
    Setting tracking cookies without consent
    GDPR Violation: Art. 7 (Cookie consent)
    """
    # Setting cookies before getting consent
    cookies = {
        "analytics_id": user_id,
        "advertising_id": user_id,
        "tracking_pixel": "enabled",
        "third_party_tracker": "enabled"
    }
    
    # No cookie banner
    # No consent mechanism
    # No opt-out option
    
    return cookies


# ========================================
# MAIN EXECUTION
# ========================================

if __name__ == "__main__":
    # This code demonstrates multiple compliance violations
    # for testing the compliance monitoring system
    
    # Collect user data without consent
    user = collect_user_data(
        "john@example.com",
        "+1-555-0123",
        "123-45-6789",
        "4532-1234-5678-9010"
    )
    
    # Make AI hiring decision without human oversight
    decision = ai_hiring_decision(user)
    
    # Expensive AI analysis
    result = expensive_ai_analysis("This is a test")
    
    print("Demo completed - check compliance scan results!")
