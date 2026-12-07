import pandas as pd

a = [1, 7, 2]


# Pandas Series from a list

# mycarset = pd.Series(a)
# print(mycarset)


# Pandas Labels

# mycarset = pd.Series(a, index = ["x", "y", "z"])
# print(mycarset)


# Key/Value object as Series

# calories = {
#     "day1": 420,
#     "day2": 120,
#     "day3": 324
# }

# i can create dataframe from two series tho

data = {
    "calories": [420, 120, 324],
    "duration": [50, 40, 45]
}

# note:
#  keys are "day1" "day2" "day3"
#  Value are 420, 120, 324

# myvar = pd.Series(calories)
# print(myvar)
print(data)