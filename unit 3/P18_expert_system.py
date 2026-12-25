# Practical 18: Rule based Expert System - car fault diagnosis
rules = [
    ({"engine_not_start", "lights_off"}, "Battery is dead"),
    ({"engine_not_start", "lights_on"}, "Starter motor or fuel problem"),
    ({"overheating"}, "Low coolant or radiator problem"),
    ({"brake_noise"}, "Brake pads are worn out"),
]
questions = {
    "engine_not_start": "Is the engine not starting?",
    "lights_off": "Are the headlights off/dim?",
    "lights_on": "Are the headlights working?",
    "overheating": "Is the engine overheating?",
    "brake_noise": "Is there noise while braking?",
}

symptoms = {k for k, q in questions.items() if input(q + " (y/n): ").lower() == "y"}

found = [d for cond, d in rules if cond <= symptoms]
print("Diagnosis:", ", ".join(found) if found else "No fault identified, visit a mechanic")
