import pandas as pd

mydataset = {
    'card': ["BMW","Volvo", "Ford"],
    'pasings': [3, 7, 2]
}

mydataset = pd.DataFrame(mydataset)

print(mydataset)

# checking pandas version
# print(pd.__version__)