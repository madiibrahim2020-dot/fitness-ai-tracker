print("-----FITNESS AI TRACKER----")

weight = float(input("Enter your weight in kg: "))
goal = input("What is your fitness goal? (bulk/cut/maintain)  ").lower()
activity_level = input("What is you actiity level? (low/medium/high) ").lower()

bmr = weight * 24

if activity_level == "low":
    calories = bmr * 1.2
elif activity_level == "medium":
    calories = bmr * 1.5
else:
    calories = bmr * 1.8

print(f"Estimated daily calories: {calories:.2f}")

if goal == "bulk":
    final_calories = calories + 300
    workout = "Focus on strength training (heavy weights, low reps)"
elif goal == "cut":
    final_calories = calories - 300
    workout = "Focus on cardio + fat burn exercises"
else:
    final_calories = calories
    workout = "Balanced training (strength + cardio)"

print(f"Target Calories: {final_calories:.2f}")
print(f"Recommended Workout: {workout}")