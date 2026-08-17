import streamlit as st
import plotly.express as px
from mealmind.data import recipe_data,customer_data,orders
from mealmind.recommender import recommend
from mealmind.forecasting import forecast

st.set_page_config(page_title="MealMind",page_icon="🥕",layout="wide")
st.title("🥕 MealMind")
st.caption("AI meal personalisation connected to demand planning and food-waste optimisation.")

recipes=recipe_data(); customers=customer_data(); history=orders(); fc=forecast(history)

a,b,c=st.columns(3)
a.metric("Recipes",len(recipes))
b.metric("Customers",len(customers))
c.metric("Forecasted weekly orders",f"{fc.forecast.sum():,.0f}")

t1,t2,t3,t4=st.tabs(["🍽️ Recommendations","📈 Demand","🥬 Ingredients","🎯 Scenario"])

with t1:
    cid=st.selectbox("Customer",customers.customer_id)
    customer=customers.loc[customers.customer_id==cid].iloc[0]
    st.write(f"Preferences: **{customer.preferred_cuisine}** · **{customer.preferred_protein}** · up to **{customer.max_calories} kcal**")
    rec=recommend(customer,recipes)
    st.dataframe(rec[["recipe","cuisine","protein","calories","prep_time","score"]].round(3),
                 hide_index=True,use_container_width=True)

with t2:
    selected=st.selectbox("Recipe",recipes.recipe)
    g=history[history.recipe==selected]
    st.plotly_chart(px.line(g,x="week",y="orders",markers=True,title=f"{selected} — historical demand"),
                    use_container_width=True)
    st.dataframe(fc.sort_values("forecast",ascending=False),hide_index=True,use_container_width=True)

with t3:
    ingredients={
        "Tomatoes":420,"Pasta":350,"Chicken":300,"Tofu":180,"Rice":260,
        "Salmon":150,"Beef":220,"Chickpeas":190,"Tortillas":240,"Coconut Milk":130
    }
    ing=__import__("pandas").DataFrame({"ingredient":list(ingredients),"base_demand":list(ingredients.values())})
    ing["forecast_demand"]=ing.base_demand*(1+fc.forecast.sum()/50000)
    ing["waste_risk"]=(ing.forecast_demand/ing.base_demand-1).clip(0,1)*100
    st.plotly_chart(px.bar(ing.sort_values("forecast_demand",ascending=False),
                           x="ingredient",y="forecast_demand",title="Projected ingredient demand"),
                    use_container_width=True)
    st.dataframe(ing.round(1),hide_index=True,use_container_width=True)

with t4:
    recipe=st.selectbox("Promotion target",recipes.recipe)
    uplift=st.slider("Promotional uplift",0,50,20)
    base=float(fc.loc[fc.recipe==recipe,"forecast"].iloc[0])
    projected=base*(1+uplift/100)
    st.metric("Projected weekly orders",f"{projected:,.0f}",f"+{projected-base:,.0f}")
    st.write("Scenario planning connects a marketing decision to expected operational demand.")
    st.info("A production version could optimise promotions jointly for customer satisfaction, inventory availability and waste.")

st.divider()
st.write("**MealMind vision:** personalisation → demand forecast → ingredient planning → lower waste.")
st.caption("Synthetic data only. Portfolio/research prototype; not affiliated with HelloFresh.")
