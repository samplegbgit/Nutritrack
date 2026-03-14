from meal_manager import add_meal
from analyzer import nutrition_summary, calorie_trend, unhealthy_days

while True:

    print("\n NutriTrack")
    print("1 Add Meal")
    print("2 Nutrition Summary")
    print("3 Calorie Trend")
    print("4 Detect Unhealthy Days")
    print("5 Exit")

    choice = input("Choose: ")

    if choice == "1":

        meal = input("Meal: ")
        calories = float(input("Calories: "))
        protein = float(input("Protein: "))
        carbs = float(input("Carbs: "))
        fat = float(input("Fat: "))

        add_meal(meal,calories,protein,carbs,fat)

    elif choice == "2":

        nutrition_summary()

    elif choice == "3":

        calorie_trend()

    elif choice == "4":

        unhealthy_days()

    elif choice == "5":

        break