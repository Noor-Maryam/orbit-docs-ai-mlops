def classify_topic(question: str, version: str = "1.0.0"):
    q = question.lower()

    keywords = {
        "password": ["password"],
        "wifi": ["wifi"],
        "printer": ["printer"],
        "security": ["security"],
        "software": ["software"]
    }

    if version == "1.1.0":
        synonyms = {
            "password": ["login", "sign in", "account access", "forgot"],
            "wifi": ["wireless", "internet connection"],
            "printer": ["printing device", "printing"],
            "security": ["secure", "phishing", "suspicious", "protect"],
            "software": ["application", "app"]
        }

        for topic, words in synonyms.items():
            keywords[topic].extend(words)

    for topic, words in keywords.items():
        if any(word in q for word in words):
            return topic

    return None


def generate_answer(question: str, version: str = "1.0.0") -> str:
    answers = {
        "password": "To reset your password, select Forgot Password on the login page.",
        "wifi": "To troubleshoot Wi-Fi, restart your router and reconnect.",
        "printer": "Check the printer connection, paper supply, and driver.",
        "security": "Never share your password. Enable multi-factor authentication.",
        "software": "Install approved software through your organization's process."
    }

    topic = classify_topic(question, version)

    if topic is None:
        return "No matching answer found. Please contact IT support."

    answer = answers[topic]

    if version == "1.1.0":
        answer += " Contact IT support if the issue continues."

    return answer
