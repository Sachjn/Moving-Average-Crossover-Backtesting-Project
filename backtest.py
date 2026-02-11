
import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("market_data.csv")
df['Date'] = pd.to_datetime(df['Date'])

# Plot Price and Moving Averages
plt.figure()
plt.plot(df['Date'], df['Close'])
plt.plot(df['Date'], df['Short_MA'])
plt.plot(df['Date'], df['Long_MA'])
plt.title("Price with Moving Averages")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Plot Cumulative Returns
plt.figure()
plt.plot(df['Date'], df['Cumulative_Market_Return'])
plt.plot(df['Date'], df['Cumulative_Strategy_Return'])
plt.title("Strategy vs Market Cumulative Return")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

print("Backtesting Complete.")
