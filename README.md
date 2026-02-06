## Project Overview

This project analyzes the relationship between **market sentiment (Fear/Greed)** and **trader behavior and performance** on Hyperliquid.

The goal is to uncover behavioral patterns that can inform  **smarter, sentiment-aware risk management and trading strategies** .

The analysis combines:

* Daily **Fear & Greed Index** data (market-level sentiment)
* **Trader-level execution data** from Hyperliquid

The project includes data analysis, behavioral segmentation, a simple predictive model, and an optional interactive dashboard.


## Objectives

* Understand how trader **performance** (PnL, win rate, volatility) differs between Fear vs Greed regimes
* Analyze how traders **change behavior** based on sentiment (trade frequency, position size, directional bias)
* Identify **distinct trader segments** based on behavior and consistency
* Propose **actionable, sentiment-aware rules of thumb**
* (Bonus) Demonstrate predictive and clustering techniques



## Project Structure

<pre class="overflow-visible! px-0!" data-start="1325" data-end="1596"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-text"><span><span>project/
├── analysis.ipynb          # Parts A, B, C + Bonus analysis
├── streamlit_app.py        # Lightweight interactive dashboard
├── data/
│   ├── fear_greed_index.csv
│   ├── historical_data.csv
│   └── merged_data.csv
├── requirements.txt
└── README.md</span></span></code></div></div></pre>


## Data Description

### Fear & Greed Index

* `timestamp` — Unix timestamp (daily)
* `value` — Sentiment score (0–100)
* `classification` — Extreme Fear, Fear, Neutral, Greed, Extreme Greed
* `date` — Human-readable date

### Hyperliquid Trader Data

* `Account` — Trader identifier
* `Timestamp` — Trade execution time
* `Size USD` — Position size
* `Side` — Buy / Sell
* `Closed PnL` — Realized profit or loss
* `Fee` — Trading fee



## Data Preparation (Part A)

* Checked for missing values and duplicates
* Converted timestamps and aligned datasets at **daily granularity**
* Merged trader activity with prevailing daily market sentiment
* Engineered key metrics:
  * Daily PnL per trader
  * Win rate
  * Trade frequency
  * Position size (risk proxy)
  * Long / Short ratio

> Explicit leverage data was not available; position size and PnL volatility were used as proxies for risk exposure.



## Analysis & Insights (Part B)

### Key Findings

1. **Performance differs by sentiment**

   Greed regimes show higher average PnL but significantly higher volatility, indicating weaker risk-adjusted performance.
2. **Behavior changes with sentiment**

   Traders increase trade frequency and position size during Greed phases, while Fear regimes encourage more conservative behavior.
3. **Trader segmentation matters**

   Consistent, low-risk traders are more resilient across sentiment regimes, while high-risk, frequent traders underperform during extreme sentiment.

Trader segments analyzed:

* High-risk vs Low-risk traders
* Frequent vs Infrequent traders
* Consistent vs Inconsistent traders


## Actionable Strategies (Part C)

**Strategy 1: Sentiment-Adaptive Risk Control**

During Greed and Extreme Greed regimes, high-risk and frequent traders should reduce position sizes and trade frequency to mitigate volatility.

**Strategy 2: Selective Participation During Fear**

Fear regimes favor disciplined execution. Consistent, low-risk traders can participate selectively, while inconsistent traders benefit from reduced exposure.

> These strategies are behavioral risk-management guidelines, not deterministic trading signals.




## Bonus Analysis

### Predictive Modeling

A simple **logistic regression model** predicts next-day trader profitability using:

* Market sentiment value
* Recent win rate
* Average position size

The model is exploratory and demonstrates how sentiment and behavior can be integrated into decision-support systems.

### Trader Clustering

Traders are clustered into behavioral archetypes using:

* Trade frequency
* Position size
* Win rate
* PnL volatility

This segmentation enables sentiment-aware, segment-specific risk controls.



## Interactive Dashboard (Optional)

A lightweight **Streamlit dashboard** enables interactive exploration of:

* Sentiment-filtered performance metrics
* Trade activity over time
* Directional bias
* PnL distributions


### Run the dashboard

<pre class="overflow-visible! px-0!" data-start="4647" data-end="4689"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>streamlit run streamlit_app.py</span></span></code></div></div></pre>
