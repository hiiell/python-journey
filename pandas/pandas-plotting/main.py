import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('data.csv')

# import pyplot from Matplotlib and visualize our DataFrame:

# df.plot()
# plt.show()

# df.plot(kind = 'scatter', x = 'Duration', y = 'Maxpulse') # SCATTER

# NOTE :
# scatter = dot
# hist = histogram

df["Duration"].plot(kind = 'hist')


plt.show()