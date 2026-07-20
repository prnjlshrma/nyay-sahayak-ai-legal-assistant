"""
Curated reference data used throughout the app: legal topic categories,
sample questions, and verified emergency helpline numbers for India.

This data is shown directly in the UI (no AI call needed) so that critical
numbers are always available even if the AI backend is down.
"""

CATEGORIES = [
    {
        "id": "police-fir",
        "label": "Police & FIR",
        "icon": "shield",
        "summary": "Filing an FIR, dealing with police, arrest rights.",
        "sample_questions": [
            "The police are refusing to file my FIR. What can I do?",
            "What are my rights if I am arrested?",
            "What is a Zero FIR and when can I use one?",
        ],
    },
    {
        "id": "women-safety",
        "label": "Women's Safety",
        "icon": "heart",
        "summary": "Harassment, domestic violence, dowry, workplace safety.",
        "sample_questions": [
            "How do I file a domestic violence complaint under the PWDVA?",
            "What counts as sexual harassment at the workplace and how do I report it?",
            "What protection does the law give against dowry harassment?",
        ],
    },
    {
        "id": "consumer",
        "label": "Consumer Rights",
        "icon": "cart",
        "summary": "Faulty products, refunds, e-commerce, consumer forums.",
        "sample_questions": [
            "A company is refusing a refund for a defective product. What can I do?",
            "How do I file a complaint on the National Consumer Helpline / e-Daakhil?",
            "What is the time limit for filing a consumer complaint?",
        ],
    },
    {
        "id": "tenant",
        "label": "Tenant & Property",
        "icon": "home",
        "summary": "Rent disputes, eviction, security deposits, agreements.",
        "sample_questions": [
            "My landlord is not returning my security deposit. What are my options?",
            "Can my landlord evict me without notice?",
            "Is an unregistered rent agreement valid in court?",
        ],
    },
    {
        "id": "employment",
        "label": "Employment",
        "icon": "briefcase",
        "summary": "Wrongful termination, unpaid wages, workplace disputes.",
        "sample_questions": [
            "I was terminated without notice or reason. Is that legal?",
            "My employer hasn't paid my full and final settlement. What can I do?",
            "What are my rights regarding maternity leave?",
        ],
    },
    {
        "id": "cyber",
        "label": "Cyber Crime",
        "icon": "shield-lock",
        "summary": "Online fraud, hacking, identity theft, cyberbullying.",
        "sample_questions": [
            "I was scammed in an online payment fraud. How do I report it?",
            "Someone created a fake profile using my photos. What can I do?",
            "How does the cybercrime.gov.in complaint portal work?",
        ],
    },
    {
        "id": "family",
        "label": "Family Law",
        "icon": "people",
        "summary": "Marriage, divorce, custody, maintenance, inheritance.",
        "sample_questions": [
            "What is the process for filing for divorce by mutual consent?",
            "How is child custody decided in India?",
            "Am I entitled to maintenance after separation?",
        ],
    },
    {
        "id": "criminal-basics",
        "label": "Criminal Law Basics",
        "icon": "book",
        "summary": "Understanding charges, bail, court process under BNS/BNSS.",
        "sample_questions": [
            "What is the difference between bailable and non-bailable offences?",
            "What does an FIR under a specific BNS section mean for me?",
            "How does the anticipatory bail process work?",
        ],
    },
]

EMERGENCY_CONTACTS = [
    {"name": "All-purpose Emergency (Police/Fire/Ambulance)", "number": "112"},
    {"name": "Police", "number": "100"},
    {"name": "Women Helpline (24x7)", "number": "1091"},
    {"name": "Domestic Abuse Helpline", "number": "181"},
    {"name": "Child Helpline", "number": "1098"},
    {"name": "Cyber Crime Helpline", "number": "1930"},
    {"name": "Senior Citizen Helpline", "number": "14567"},
    {"name": "National Legal Services Authority (Free Legal Aid)", "number": "15100"},
    {"name": "Ambulance", "number": "102"},
]

DISCLAIMER = (
    "This assistant gives general legal information based on Indian law to help "
    "you understand your situation and options. It is not a lawyer and does not "
    "provide legal advice for your specific case. For anything serious, urgent, "
    "or high-stakes, please consult a licensed advocate or your nearest District "
    "Legal Services Authority (DLSA) — free legal aid is available to eligible "
    "citizens under the Legal Services Authorities Act."
)


def get_category(category_id):
    for c in CATEGORIES:
        if c["id"] == category_id:
            return c
    return None
