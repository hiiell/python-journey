import pandas as pd

df = pd.read_csv('data.csv')

# print(df.head(10))
# print(df.head) # read the last 5 

# There is also a tail() method for viewing the last rows of the DataFrame.

# The tail() method returns the headers and a specified number of rows, starting from the bottom
# print(df.tail())

print(df.info()) #Print information about the data
