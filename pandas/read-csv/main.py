import pandas as pd

df = pd.read_csv("data.csv")

pd.options.display.max_rows = 9999 #set max rows to 9999


print(df.to_string())
# Note: If you have a large DataFrame with many rows, Pandas will only return the first 5 rows, and the last 5 rows:
print(df) #method

print(pd.options.display.max_rows) # check the maxrows
