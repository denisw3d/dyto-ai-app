class TechnologyAssistant:
    """Dyto AI's technology specialist."""

    def respond(self, message, state=None):
        m = message.lower().strip()

        if not m:
            return "What technology question can I help you with?"

        if any(x in m for x in ["python", "programming", "coding", "code"]):
            return (
                "TECHNOLOGY: I can help with programming, "
                "Python, debugging and software development."
            )

        if any(x in m for x in ["computer", "laptop", "chromebook"]):
            return (
                "TECHNOLOGY: I can help with computer setup, "
                "troubleshooting and hardware."
            )

        if any(x in m for x in ["internet", "wifi", "network"]):
            return (
                "TECHNOLOGY: I can help troubleshoot internet, "
                "Wi-Fi and network problems."
            )

        if any(x in m for x in ["android", "application", "app", "software"]):
            return (
                "TECHNOLOGY: I can help with Android applications, "
                "software and mobile technology."
            )

        return (
            "TECHNOLOGY: Please describe your technology "
            "question so I can assist you."
        )

