from interrupt_handler import InterruptHandler


ih = InterruptHandler()

events = [
    ("uh", True),
    ("umm okay stop", True),
    ("hmm", False),
    ("wait wait", True),
    ("haan", True),
]

print("\nSimulated Event Loop:\n")

for text, speaking in events:
    print(f"Input: {text} | agent speaking: {speaking} → {ih.process(text, speaking)}")
