# MealMind — AI Meal Personalisation & Food-Waste Optimisation

MealMind is a portfolio prototype exploring how HelloFresh-style meal personalisation can be connected to operational planning.

Instead of building only a meal recommender, MealMind asks a broader question:

> **How can personalised recommendations increase customer relevance while helping predict ingredient demand and reduce food waste?**

The system combines customer preference modelling, meal similarity, demand forecasting and ingredient-level waste-risk analysis in one interactive dashboard.

## Product idea

```text
Customer preferences
        ↓
Meal recommendation
        ↓
Expected meal demand
        ↓
Ingredient demand
        ↓
Inventory / waste risk
        ↓
Promotion & planning decisions
```

## Features

- Synthetic customer and recipe dataset
- Customer preference profiles
- Content-based meal recommendations
- Nutrition and ingredient similarity
- Weekly demand forecasting
- Ingredient-level demand aggregation
- Waste-risk scoring
- Promotion scenario analysis
- Interactive Streamlit dashboard

## Why this is interesting

A recommendation engine normally optimises for:

**"Will this customer like this meal?"**

MealMind adds a second objective:

**"What happens operationally if many customers choose it?"**

This creates a simple multi-objective decision layer balancing:

- Customer relevance
- Expected demand
- Ingredient availability
- Waste risk

## Recommendation model

Each recipe is represented using features such as:

- Cuisine
- Protein
- Calories
- Preparation time
- Vegetarian/vegan status
- Ingredient profile

A customer preference vector is created from their historical choices.

Recommendation scores combine:

```text
Recommendation score
=
content similarity
+ preference affinity
+ popularity
- waste-risk penalty
```

The weights are transparent and can be tuned.

## Demand model

The prototype generates weekly historical orders and estimates future demand using a simple trend-based model.

A production system could replace this baseline with:

- XGBoost
- LightGBM
- Prophet
- Temporal Fusion Transformers
- Hierarchical time-series forecasting

## Ingredient demand

Predicted recipe demand is converted into ingredient demand:

```text
Recipe demand × ingredient quantity
                ↓
       ingredient forecast
                ↓
       waste-risk estimate
```

This connects customer recommendations with supply-chain consequences.

## Scenario analysis

The dashboard lets a user simulate a promotion:

> "What if we increase promotion of a recipe by 20%?"

MealMind estimates the resulting recipe demand and highlights ingredients whose projected demand changes significantly.

## Dashboard

### 🍽️ Recommendations
Select a customer and receive ranked meal recommendations with explanations.

### 📈 Demand
Explore weekly recipe demand and forecasts.

### 🥬 Ingredients
View projected ingredient demand and waste-risk scores.

### 🎯 Scenario planner
Adjust promotional uplift and see the operational effect.

## Architecture

```text
Customer history ──→ Preference model ──┐
                                       ↓
Recipe catalogue ──→ Similarity ──→ Recommendation
                                       ↓
                               Expected orders
                                       ↓
Historical orders ──→ Forecast ────────┤
                                       ↓
                              Ingredient demand
                                       ↓
                              Waste-risk analysis
```

## Technology

Python · Pandas · NumPy · scikit-learn · Plotly · Streamlit

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Structure

```text
MealMind/
├── app.py
├── requirements.txt
├── README.md
└── mealmind/
    ├── __init__.py
    ├── data.py
    ├── recommender.py
    └── forecasting.py
```

## Limitations

The current application uses synthetic data. It is a portfolio/research prototype and does not represent HelloFresh's actual customer, recipe, inventory or operational data.

The forecasting model is intentionally simple. Real deployment would require production data, seasonality, promotions, substitution effects, regional supply constraints and uncertainty estimation.

## Future development

### Multimodal recommendations
Use recipe images, descriptions and nutritional data together through embeddings.

### Better forecasting
Build hierarchical forecasts from customer → recipe → region → ingredient.

### Reinforcement learning
Optimise weekly promotions against both customer satisfaction and waste.

### Real-time inventory feedback
Allow recommendations to react to ingredient availability.

### Sustainability objective
Add estimated carbon and packaging impact to the recommendation objective.

## Vision

MealMind aims to demonstrate a broader idea:

> **Personalisation and operations do not have to be separate optimisation problems.**

The strongest recommendation may be the one that a customer loves, is operationally feasible and uses ingredients efficiently.
