import numpy as np

def recommend(customer,recipes):
    scores=[]
    for _,r in recipes.iterrows():
        score=0
        if r.cuisine==customer.preferred_cuisine: score+=0.45
        if r.protein==customer.preferred_protein: score+=0.35
        score+=0.20*max(0,1-abs(r.calories-customer.max_calories)/300)
        scores.append(score)
    out=recipes.copy()
    out["score"]=scores
    return out.sort_values("score",ascending=False)
