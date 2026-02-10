<h1 align="center">
  <img src="https://img.icons8.com/external-tal-revivo-shadow-tal-revivo/24/external-tesla-an-american-automotive-and-energy-company-the-company-specializes-in-electric-car-manufacturing-logo-shadow-tal-revivo.png" width="40"/>
  Tesla Stock Market Analysis and Forecasting using Data Science
</h1>

<p align="center">
  Python • Machine Learning • Data Analysis • Forecasting • Power BI Dashboard
</p>

<p align="center"> <img src="https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExdWw2ZmM4c3Nrc2h2NTk3cXRrNmNtbGNsamg2bHJiM2hyNTFoYmk0eiZlcD12MV9naWZzX3NlYXJjaCZjdD1n/xUOxf2kbJ5lUPeptT2/giphy.gif" alt="sharaf-ahmed-dev" /> </p>


##  Overview

This project analyzes Tesla Inc. (TSLA) stock market data using Python and Machine Learning to support data-driven decision-making. The study applies data science techniques including data preprocessing, exploratory data analysis (EDA), statistical analysis, and Linear Regression forecasting to predict Tesla’s next-day closing stock price.

The project also generates visual insights and supports business intelligence dashboards for executive-level monitoring.

This project was developed as part of the **Business Process Support (BPS) module assignment**.

---

##  Objectives

* Collect real historical stock data from Yahoo Finance
* Clean and preprocess financial time-series data
* Perform exploratory data analysis (EDA)
* Identify trends and statistical relationships
* Build a machine learning model for price forecasting
* Evaluate model performance using standard metrics
* Generate visualizations for business intelligence dashboards


##  Dataset Information

* Company: Tesla Inc. (TSLA)
* Source: Yahoo Finance
* Period: January 2021 – January 2026
* Records: 1,255 trading days
* Features:

  * Date
  * Open price
  * Close price
  * High price
  * Low price
  * Trading volume

---

##  Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-learn
* yFinance
* Power BI (Dashboard Integration)


##  Data Preprocessing Steps

* Removed duplicate records
* Removed missing values
* Converted Date column to datetime format
* Sorted data chronologically
* Created new features:

  * 30-Day Moving Average
  * Next-Day Closing Price (Target Variable)

Final cleaned dataset was exported for dashboard integration.

---

##  Exploratory Data Analysis

### Tesla Closing Price Trend
<p align="center"><img align="center" alt="Price Trend" height="400px" width="600px" src="images/TeslaPriceTrend.png">
<p align="center">Shows overall stock price movement over time.</p>
<p/>


### Tesla Trading Volume
<p align="center"><img align="center" alt="Volume" height="400px" width="600px" src="images/TeslaVolume.png">
<p align="center">Shows volume fluctuations and trading activity.</p>
</p>


### Open vs Close Price Relationship

Pearson Correlation:

```
r = 0.994
p-value = 0.00000
```

<p align="center"><img align="center" alt="Open vs Close" height="230px" width="600px" src="images/open_vs_close.png"><br>
<p align="center">This indicates a very strong positive correlation.</p>
</p>


### 30-Day Moving Average Trend

<p align="center"><img align="center" alt="Moving Average" height="400px" width="600px" src="images/TeslaClosingPrice_with_30-DayMovingAverage.png">
<p align="center">Helps identify long-term trends and smooth fluctuations.</p>
</p>


##  Machine Learning Model

Model Used: Linear Regression

Pipeline:

* StandardScaler (feature scaling)
* Linear Regression model

Feature:

```
Input: Current Closing Price
Output: Next-Day Closing Price
```


##  Model Performance

| Metric   | Value     |
| -------- | --------- |
| R² Score | 0.9807    |
| MAE      | 7.78 USD  |
| MSE      | 119.37    |
| RMSE     | 10.93 USD |

The model explains approximately **98% of price variation**, showing strong predictive performance for short-term forecasting.


##  Prediction Validation


<p align="center"><img align="center" alt="Validation" height="400px" width="600px" src="images/RegressionValidationPlot.png">
<p align="center">Actual vs Predicted comparison</p>
</p>


##  Forecast Results

<p align="center"><img align="center" alt="Forecast"  width="600px" src="images/Tesla_Actual_vs_Forecast_Tomorrow.png">
<p align="center">Forecasted prices closely follow actual stock prices.</p>
</p>

---

##  Business Intelligence Dashboard

An interactive Power BI dashboard was created to support executive decision-making, including:

* Price trends
* Forecast data
* Trading volume
* Key performance indicators

<p align="center"><img align="center" alt="Dashboard" height="400px" width="600px" src="PowerBi Dashboard/Tesla_Dashboard.png"></p>



##  Key Features

* Real-world financial dataset
* Complete data science workflow
* Statistical analysis and visualization
* Machine learning forecasting model
* Business intelligence dashboard integration
* Reproducible pipeline


##  Business Value

This project demonstrates how predictive analytics can support business processes such as:

* Financial monitoring
* Risk analysis
* Executive decision-making
* Market trend analysis

---

## 👨‍💻 Author

Software Engineering Undergraduate<br>
Business Process Support (BPS) Module Project

This project demonstrates practical application of data science, machine learning, and business intelligence techniques for real-world stock market analysis and forecasting.


## Project Purpose

This project was developed for academic and portfolio purposes. It demonstrates practical skills in financial data analysis, data visualization, and machine learning–based forecasting using real-world stock market data.

The project highlights the complete data science workflow, including data collection, cleaning, exploratory analysis, predictive modeling, and dashboard-ready visualizations using Python and industry-standard libraries.
