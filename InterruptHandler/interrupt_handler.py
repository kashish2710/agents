# interrupt_handler.py

class InterruptHandler:
    def __init__(self, ignored_words=None, command_words=None, confidence_threshold=0.6):
        self.ignored_words = ignored_words or ["uh", "umm", "hmm", "haan"]
        self.command_words = command_words or ["stop", "wait", "listen", "no", "hold on"]
        self.confidence_threshold = confidence_threshold

    def process(self, text, agent_speaking, confidence=1.0):
        """
        Returns:
            "IGNORE"    → Ignore filler/low-value segments
            "INTERRUPT" → Real interruption detected
            "REGISTER"  → Normal speech
        """

        text = text.strip().lower()

        # 1. Low-confidence audio → ignore
        if confidence < self.confidence_threshold:
            return "IGNORE"

        words = text.split()

        # 2. If agent is speaking
        if agent_speaking:
            # If ALL words are fillers → ignore
            if all(w in self.ignored_words for w in words):
                return "IGNORE"

            # If any real command in sentence → interrupt
            if any(w in self.command_words for w in words):
                return "INTERRUPT"

            # Mixed or unclear → interrupt (safe fallback)
            return "INTERRUPT"

        # 3. Agent silent → register as normal speech
        return "REGISTER"
