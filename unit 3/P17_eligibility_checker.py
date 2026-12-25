# Practical 17: Legal Eligibility Checker
age = int(input("Enter age [20]: ") or 20)
citizen = (input("Indian citizen? (y/n) [y]: ") or "y").lower() == "y"
license_test = (input("Passed driving test? (y/n) [y]: ") or "y").lower() == "y"

print("Voting:", "Eligible" if age >= 18 and citizen else "Not eligible")
print("Driving:", "Eligible" if age >= 18 and license_test else "Not eligible")
print("Employment:", "Eligible" if age >= 18 else "Not eligible")
