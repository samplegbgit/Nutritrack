import pandas as pd
import matplotlib.pyplot as plt

FILE = "meals.csv"

def nutrition_summary():

    df = pd.read_csv(FILE)

    totals = df[["Calories","Protein","Carbs","Fat"]].sum()

    print("\nNutrition Summary")
    print(totals)

def calorie_trend():

    df = pd.read_csv(FILE)

    df["Day"] = range(1,len(df)+1)

    plt.plot(df["Day"],df["Calories"])
    plt.title("Calorie Intake Trend")
    plt.xlabel("Day")
    plt.ylabel("Calories")
    plt.show()


def unhealthy_days():

    df = pd.read_csv(FILE)

    avg = df["Calories"].mean()

    print("\nHigh Calorie Days")

    for _,row in df.iterrows():

        if row["Calories"] > avg*1.5:
            print(row["Date"],row["Calories"])