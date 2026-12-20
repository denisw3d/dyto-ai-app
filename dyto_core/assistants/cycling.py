class CyclingAssistant:
    """Dyto AI's specialist cycling assistant."""

    def respond(self, message, state=None):
        m = message.lower().strip()

        if not m:
            return "What would you like to know about cycling?"

        if any(x in m for x in ["puncture", "flat tyre", "flat tire"]):
            return (
                "CYCLING: Check the tyre for sharp objects, "
                "inspect the tube and patch or replace it."
            )

        if any(x in m for x in ["brake", "brakes"]):
            return (
                "CYCLING: Inspect your brake pads, cables and "
                "rotor or rim. Ensure the brakes engage properly."
            )

        if any(x in m for x in ["gear", "gears", "shifting"]):
            return (
                "CYCLING: Check your gear cables, derailleur "
                "alignment and chain condition."
            )

        if any(x in m for x in ["bicycle", "bike", "cycling", "cyclist"]):
            return (
                "CYCLING: I can help with bicycle maintenance, "
                "repairs, safety and cycling trips."
            )

        return (
            "CYCLING: Please describe your bicycle question "
            "so I can help you."
        )

