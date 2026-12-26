"""Practical 18: Rule-based expert system for car fault diagnosis."""
RULES = [
    ({"no_start", "lights_dim"}, "Battery is weak or dead"),
    ({"no_start", "fuel_empty"}, "Out of fuel"),
    ({"overheating", "coolant_low"}, "Coolant leak"),
    ({"noise_braking"}, "Worn brake pads"),
]
SYMPTOMS = ["no_start", "lights_dim", "fuel_empty", "overheating",
            "coolant_low", "noise_braking"]

observed = {s for s in SYMPTOMS
            if input(f"{s.replace('_', ' ')}? (y/n): ").lower() == "y"}
found = [d for cond, d in RULES if cond <= observed]
print("Diagnosis:", "; ".join(found) if found else "Unknown, see a mechanic")
