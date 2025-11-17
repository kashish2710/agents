from interrupt_handler import InterruptHandler


ih = InterruptHandler()

tests = [
    ("uh", True, 1.0, "IGNORE"),
    ("umm", True, 1.0, "IGNORE"),
    ("stop", True, 1.0, "INTERRUPT"),
    ("umm okay stop", True, 1.0, "INTERRUPT"),
    ("haan", True, 1.0, "IGNORE"),
    ("hmm", False, 1.0, "REGISTER"),
    ("no wait", True, 1.0, "INTERRUPT"),
    ("random sentence", True, 1.0, "INTERRUPT"),
    ("umm", True, 0.4, "IGNORE"),
]

print("Running Interrupt Handler Tests...\n")

i = 1
for text, sp, conf, expected in tests:
    result = ih.process(text, sp, conf)
    if result == expected:
        print(f"TEST {i}: PASSED ✓ ({text} → {result})")
    else:
        print(f"TEST {i}: FAILED ✗ ({text} → got {result}, expected {expected})")
    i += 1
