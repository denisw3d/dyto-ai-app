class BusinessAssistant:
    """Dyto AI's business specialist."""

    def respond(self, message, state=None):
        m = message.lower().strip()

        if not m:
            return "What business question can I help you with?"

        if any(x in m for x in ["marketing", "advertising", "promotion"]):
            return (
                "BUSINESS: I can help with marketing strategies, "
                "advertising and customer acquisition."
            )

        if any(x in m for x in ["profit", "revenue", "sales", "pricing"]):
            return (
                "BUSINESS: I can help with pricing, sales, "
                "revenue and profit calculations."
            )

        if any(x in m for x in ["startup", "business idea", "entrepreneur"]):
            return (
                "BUSINESS: I can help develop business ideas, "
                "business plans and startup strategies."
            )

        if any(x in m for x in ["customer", "clients", "branding"]):
            return (
                "BUSINESS: I can help with customer relationships, "
                "branding and business growth."
            )

        if any(x in m for x in ["budget", "expenses", "cost"]):
            return (
                "BUSINESS: I can help with budgeting, "
                "expense tracking and financial planning."
            )

        return (
            "BUSINESS: Please describe your business question "
            "so I can assist you."
        )


