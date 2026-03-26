import re

# Helper to strip boilerplate lead-ins from assistant responses
def strip_assistant_leadin_boilerplate(text: str) -> str:
    leadin_patterns = [
        r"^Here (is|are) (what|the|a)\b.*?:\s*",  # e.g., "Here is what you asked for:"
        r"^(Let me|I'll)\b.*?:\s*",               # e.g., "Let me explain:"
        r"^Thanks for.*?:\s*",                    # e.g., "Thanks for your question:"
        r"^(Let's|Shall we|Would you like)\b.*?:\s*", # fluff
        r"^I can.*?(if you.*?|just let me know).*",   # follow-ups
        r"^(This|Please).*(does not|is not).*",       # disclaimers
    ]

    # Keep short affirmatives like "Sure!" intact
    if re.match(r"^(Sure|Absolutely|Of course|Definitely)[.!]?\s*$", text.strip()):
        return text.strip()

    for pattern in leadin_patterns:
        text = re.sub(pattern, "", text, flags=re.IGNORECASE)

    return text.strip()