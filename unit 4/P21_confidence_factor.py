# Practical 21: Confidence factors
def combine(cf1, cf2):
    return cf1 + cf2 * (1 - cf1)

evidence = {"fever": 0.8, "cough": 0.6, "body_ache": 0.5}

# rule: (symptom, confidence of rule for flu)
rules = [("fever", 0.7), ("cough", 0.5), ("body_ache", 0.4)]

total = 0
for symptom, rule_cf in rules:
    cf = evidence[symptom] * rule_cf
    total = combine(total, cf)
    print(f"{symptom}: CF = {cf:.2f}, combined = {total:.3f}")

print(f"Confidence that patient has flu: {total * 100:.1f}%")
