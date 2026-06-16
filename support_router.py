# =====================================================================
# MULTI-LINGUAL SUPPORT ROUTER & NLP CLASSIFIER
# =====================================================================
import json

def analyze_ticket(ticket_text):
    """
    Parses unstructured text, detects language, and flags operational urgency.
    """
    text_lower = ticket_text.lower()
    
    # 1. Language Detection (Rule-based string manipulation)
    hawaiian_keywords = ["aloha", "mahalo", "kokua", "kns", "pilikia"]
    language = "English"
    for word in hawaiian_keywords:
        if word in text_lower:
            language = "Hawaiian/Pacific Rim"
            break
            
    # 2. Semantic Keyword Evaluation (Urgency Flagging)
    high_priority_keywords = ["urgent", "breach", "down", "error", "pilikia"]
    urgency = "Standard"
    for word in high_priority_keywords:
        if word in text_lower:
            urgency = "HIGH PRIORITY (SYSTEM BREACH)"
            break
            
    # 3. Regional Desk Routing
    desk = "Global Support Queue"
    if language == "Hawaiian/Pacific Rim":
        desk = "Honolulu Operations Desk"
    if "breach" in text_lower:
        desk = "Cyber Incident Response Team (CIRT)"
        
    return {
        "text_preview": ticket_text[:40] + "...",
        "detected_language": language,
        "urgency_level": urgency,
        "assigned_desk": desk
    }

def process_communication_stream():
    print("⚙️  [NLP GATEWAY] Ingesting unstructured client streams...\n")
    
    # Simulated inbound client emails/tickets
    unstructured_stream = [
        "Hello, I need help resetting my account password.",
        "URGENT: Our main database is down and showing a breach error code.",
        "Aloha team, we need kokua with our new dashboard setup, mahalo!"
    ]
    
    processed_payloads = []
    for text in unstructured_stream:
        structured_data = analyze_ticket(text)
        processed_payloads.append(structured_data)
        
    # Output Structural JSON Payload
    print("=========================================================")
    print("           AUTOMATED JSON ROUTING PAYLOAD                ")
    print("=========================================================")
    print(json.dumps(processed_payloads, indent=4))
    print("=========================================================\n")

if __name__ == "__main__":
    process_communication_stream()
