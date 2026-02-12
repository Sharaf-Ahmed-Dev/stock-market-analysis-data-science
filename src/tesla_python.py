import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import matplotlib.pyplot as plt

tesla_h_data = yf.download("TSLA", start="2021-01-23", end="2026-01-23")

tesla_h_data.head()

tesla_h_data.tail()

# remove 2nd column headers
tesla_h_data.columns = tesla_h_data.columns.droplevel(1)

tesla_h_data.head()

tesla_h_data.isnull().sum()

# if all values are null in the row then drops the row
tesla_h_data = tesla_h_data.dropna(how = "all")

# dlt duplicate rows
tesla_h_data = tesla_h_data.drop_duplicates()

# convert "Date" index to column
tesla_h_data = tesla_h_data.reset_index()

# convert "Date" To Datetime format
tesla_h_data['Date'] = pd.to_datetime(tesla_h_data['Date'])

tesla_h_data = tesla_h_data.sort_values(by='Date')

tesla_h_data.head()

# remove unwanted column label
tesla_h_data.columns.name = None

tesla_h_data.head()

tesla_h_data.info()

plt.figure(figsize=(16,6))
plt.plot(tesla_h_data['Date'], tesla_h_data['Close'] , color = "tab:red")
plt.title('Tesla Closing Price Trend Over Time')
plt.xlabel('Date')
plt.ylabel('Closing Price (USD)')
plt.tight_layout()
plt.grid(True)
plt.savefig('TeslaPriceTrend.png', dpi=200)
plt.show()

plt.figure(figsize=(16,6))
plt.plot(tesla_h_data['Date'], tesla_h_data['Volume'] , color = "tab:orange" , linewidth=1.2)
plt.title('Tesla Trading Volume Over Time')
plt.xlabel('Date')
plt.ylabel('Trading Volume')
plt.tight_layout()
plt.grid(True)
plt.savefig('TeslaVolume.png', dpi=200)
plt.show()

plt.figure(figsize=(10,6))
plt.scatter(tesla_h_data['Open'], tesla_h_data['Close'], s=10, alpha=0.4 , color = "tab:blue")
plt.title('Open vs Close Prices')
plt.xlabel('Open (USD)')
plt.ylabel('Close (USD)')
plt.grid(True)
plt.tight_layout()
plt.savefig('open_vs_close.png', dpi=200)
plt.show()

from scipy.stats import pearsonr

r, p = pearsonr(tesla_h_data['Open'], tesla_h_data['Close'])

print(f'Pearson correlation (r): {r:.3f}')
print(f'p-value: {p:.5f}')

plt.figure(figsize=(10,5))
plt.hist(tesla_h_data['Close'], bins=30 , color = "tab:purple")
plt.title('Distribution of Closing Prices')
plt.xlabel('Close Price')
plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig('DistributionOfClosingPrices.png', dpi=200)
plt.show()

tesla_h_data['Moving_Avg_30'] = tesla_h_data['Close'].rolling(window=30).mean()

plt.figure(figsize=(16,6))
plt.plot(tesla_h_data['Date'], tesla_h_data['Close'], label='Actual Close' , color = "tab:red")
plt.plot(tesla_h_data['Date'], tesla_h_data['Moving_Avg_30'], label='30-Day Moving Average' , color = "blue")
plt.xlabel("Date")
plt.ylabel("Price (USD)")
plt.title("Tesla Closing Price with 30-Day Moving Average")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig('TeslaClosingPrice_with_30-DayMovingAverage.png', dpi=200)
plt.show()

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

# Create forecasting target
tesla_h_data['Tomorrow_Close'] = tesla_h_data['Close'].shift(-1)
tesla_h_data = tesla_h_data.dropna().copy()

# Feature & target
X = tesla_h_data[['Close']]
y = tesla_h_data['Tomorrow_Close']

X_train, X_test, y_train, y_test = train_test_split(
    X, y,test_size=0.2,random_state=42)

# ML Pipeline
pipeline = Pipeline([
    ('scaler', StandardScaler()), # preprocessing
    ('model', LinearRegression()) # Modeling
])

# Train Model
pipeline.fit(X_train, y_train)

# Make Predictions
y_pred = pipeline.predict(X_test)

r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)

print("MODEL PERFORMANCE (Linear Regression)")
print("R² Score:", r2)
print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)

plt.figure(figsize=(10,6))

# Actual vs Predicted
plt.scatter(y_test, y_pred, alpha=0.5, label="Actual vs Predicted")

# Perfect prediction reference line
plt.plot([y_test.min(), y_test.max()],
         [y_test.min(), y_test.max()],
         color='red', linewidth=2, label="Perfect Prediction")

plt.xlabel("Actual Tomorrow Close")
plt.ylabel("Predicted Tomorrow Close")
plt.title("Linear Regression Forecast: Actual Closing Price vs Predicted Closing Price")
plt.grid(True)
plt.tight_layout()
plt.legend()
plt.savefig('RegressionValidationPlot.png', dpi=200)
plt.show()

# add new column forecast close
tesla_h_data['Forecast_Close'] = pipeline.predict(X)

tesla_h_data.head()

plt.figure(figsize=(16,6))
plt.plot(tesla_h_data['Date'], tesla_h_data['Tomorrow_Close'], label='Actual Tomorrow Close', color="tab:red")
plt.plot(tesla_h_data['Date'], tesla_h_data['Forecast_Close'], label='Forecast Tomorrow Close', color="tab:green")

plt.xlabel("Date")
plt.ylabel("Price (USD)")
plt.title("Actual Closing Price vs Forecasted Next-Day Closing Price")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig('Tesla_Actual_vs_Forecast_Tomorrow.png', dpi=200)
plt.show()

tesla_h_data.to_csv('tesla_final_dataset.csv', index=False)