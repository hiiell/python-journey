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

# x = df["Calories"].mean() # The mean can be replace with Median or "Mode(the value that appears most frequetnly"
# df.fillna({"Calories": x}, inplace=True)
# print(df.to_string())


#CASE 2 : REMOVE WRONG FORMAT ( WITHOUT csv.data FILE, alternative is @data.md LOL )


# df.['Date'] = pd.to_datetime(df['Date'], format='mixed') # Convert to date:

# df.dropna(subset=['Date'], inplace = True) # Remove rows with a NULL value in the "Date" column

# print(df.to_string())


# Case 3 : REMOVE WRONG DATA


# for x in df.index:
#     if df.loc[x, duration] > 120: # Loop through all values in the "Duration" column.
#         df.loc[x, duration] = 120 # If the value is higher than 120, set it to 120:

# Another way of handling wrong data is to remove the rows that contains wrong data.
# This way you do not have to find out what to replace them with, and there is a good chance you do not need them to do your analyses.

# for x in df.index:
#   if df.loc[x, "Duration"] > 120: # Delete rows where "Duration" is higher than 120:
#     df.drop(x, inplace = True)


#  CASE 4 : REMOVE DUPLICATE DATA

print(df.duplicated()) # Returns True for every row that is a duplicate, otherwise False:
df.drop_duplicates(inplace = True) # Remove all duplicates:
