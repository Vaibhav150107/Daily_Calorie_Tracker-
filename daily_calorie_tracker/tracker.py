# tracker.py
# Author: Vaibhav Vashist
# Date: 2025-10-07
# Project Title: Daily Calorie Tracker
print("Welcome to the Daily Calorie Tracker!")
print("This app helps you log your meals and keep track of your daily calorie intake.")
print("You can enter your meals and their calorie amounts, then see a summary of your consumption.")
print("Let’s get started on your journey to healthier eating!")

meal_count = int(input("How many meals would you like to log today? "))

meal_names = []
calorie_amounts = []

# Input meal details   
for i in range(meal_count):
    print(f"\nMeal {i + 1}:")
    meal = input("Enter meal name (e.g., Breakfast, Lunch): ")
    calories = float(input("Enter calorie amount for this meal: "))
    
    meal_names.append(meal)
    calorie_amounts.append(calories)

    # Calculate total and average
total_calories = sum(calorie_amounts)
average_calories = total_calories / meal_count

# Ask for user's calorie limit
calorie_limit = float(input("\nWhat is your daily calorie limit? "))

# Display results
print("\n--- Daily Summary ---")

print("Meal Name\tCalories")
print("-----------------------------")
for meal, cal in zip(meal_names, calorie_amounts):
    print(f"{meal:<12}\t{cal}")
print("-----------------------------")

print(f"Total calories consumed: {total_calories}")
print(f"Average calories per meal: {average_calories:.2f}")

# Compare to limit
if total_calories > calorie_limit:
    print("⚠️ You exceeded your daily calorie limit.")
elif total_calories < calorie_limit:
    print("✅ You're under your daily calorie limit.")
else:
    print("👌 You exactly met your calorie limit.")


# Saving Session Log
    import datetime

# Ask user if they want to save the session log
save_log = input("\nWould you like to save this session summary to a file? (yes/no): ").strip().lower()

if save_log in ['yes', 'y']:
    filename = "calorie_log.txt"

    try:
        with open(filename, "w") as file:
            file.write("Daily Calorie Tracker - Session Log\n")
            file.write(f"Date/Time: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            file.write("Meal Name\tCalories\n")
            file.write("-----------------------------\n")
            for meal, cal in zip(meal_names, calorie_amounts):
                file.write(f"{meal:<12}\t{cal:.2f}\n")
            file.write("-----------------------------\n")
            file.write(f"Total calories consumed: {total_calories:.2f}\n")
            file.write(f"Average calories per meal: {average_calories:.2f}\n")
            file.write(f"Daily calorie limit: {calorie_limit:.2f}\n")

            # Add calorie status
            if total_calories > calorie_limit:
                file.write("Status: Exceeded daily calorie limit.\n")
            elif total_calories < calorie_limit:
                file.write("Status: Under daily calorie limit.\n")
            else:
                file.write("Status: Exactly met the daily calorie limit.\n")

        print(f"✅ Session successfully saved to '{filename}'.")

    except Exception as e:
        print(f"❌ Error saving session: {e}")
else:
    print("Session not saved.")

print("Thank you for using the Daily Calorie Tracker! Stay healthy!")