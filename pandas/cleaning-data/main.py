import pandas as pd
df = pd.read_csv('data.csv')

# CASE 1 : EMPTY CELLS

# new_df = df.dropna() # Return a new Data Frame with no empty cells:
# print(new_df.to_string())

# df.dropna(inplace = True) # Remove all rows with NULL values
# print(df.to_string())

# df.fillna(6012, inplace = True) # replace the empty cells with 6012
# print(df.to_string())

# df.fillna({"Calories": 130}, inplace=True) #Replace NULL values in the "Calories" columns with the number 130:
# print(df.to_string())

x = df["Calories"].mean() # The mean can be replace with Median or "Mode(the value that appears most frequetnly"
df.fillna({"Calories": x}, inplace=True)
print(df.to_string())
