import numpy as np
import pandas as pd

CUISINES=["Italian","Mexican","Indian","Mediterranean","Asian","American"]
PROTEINS=["Chicken","Beef","Fish","Tofu","Vegetarian"]
recipes=[
("Creamy Tomato Pasta","Italian","Vegetarian",560,25),
("Chilli Lime Chicken","Mexican","Chicken",510,30),
("Coconut Curry","Indian","Tofu",530,35),
("Herb Salmon","Mediterranean","Fish",480,25),
("Korean Beef Bowl","Asian","Beef",590,30),
("Veggie Burrito","Mexican","Vegetarian",520,25),
("Tikka Masala","Indian","Chicken",610,35),
("Teriyaki Tofu","Asian","Tofu",450,25),
("Garlic Butter Fish","American","Fish",500,30),
("Mediterranean Chickpea Bowl","Mediterranean","Vegetarian",430,20),
]

def recipe_data():
    return pd.DataFrame(recipes,columns=["recipe","cuisine","protein","calories","prep_time"])

def customer_data(n=300,seed=23):
    rng=np.random.default_rng(seed)
    return pd.DataFrame({
        "customer_id":range(1,n+1),
        "preferred_cuisine":rng.choice(CUISINES,n),
        "preferred_protein":rng.choice(PROTEINS,n),
        "max_calories":rng.integers(450,700,n)
    })

def orders(seed=23):
    rng=np.random.default_rng(seed)
    r=recipe_data()
    rows=[]
    for week in range(1,13):
        for _,x in r.iterrows():
            base=rng.integers(180,500)
            trend=1+(week-1)*rng.uniform(.005,.025)
            rows.append([week,x.recipe,int(base*trend+rng.normal(0,25))])
    return pd.DataFrame(rows,columns=["week","recipe","orders"])
