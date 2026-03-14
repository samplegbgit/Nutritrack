import pandas as pd
import os
from datetime import datetime

FILE = "meals.csv"

def init_file():

    if not os.path.exists(FILE):
        df = pd.DataFrame(columns=[
            "Date","Meal","Calories","Protein","Carbs","Fat"
        ])
        df.to_csv(FILE,index=False)

def add_meal(meal, calories, protein, carbs, fat):

    init_file()

    df = pd.read_csv(FILE)

    today = datetime.now().strftime("%Y-%m-%d")

    new = {
        "Date":today,
        "Meal":meal,
        "Calories":calories,
        "Protein":protein,
        "Carbs":carbs,
        "Fat":fat
    }

    df = pd.concat([df,pd.DataFrame([new])],ignore_index=True)
    df.to_csv(FILE,index=False)