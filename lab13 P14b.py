#14b) Creating a pair plot for a DataFrame of 4laptops.csv

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
df2 = pd.read_csv("C:/Users/Chandana D/Downloads/4laptops.csv")
sns.pairplot(df2)
plt.show()
