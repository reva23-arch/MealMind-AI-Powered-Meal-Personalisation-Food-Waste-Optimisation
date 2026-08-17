import numpy as np

def forecast(orders):
    rows=[]
    for recipe,g in orders.groupby("recipe"):
        g=g.sort_values("week")
        x=g.week.to_numpy(); y=g.orders.to_numpy()
        slope,intercept=np.polyfit(x,y,1)
        pred=max(0,slope*13+intercept)
        rows.append([recipe,pred,slope])
    return __import__("pandas").DataFrame(rows,columns=["recipe","forecast","weekly_growth"])
