import pandas as pd
import numpy as np 
from pandas import read_csv

import pandas as pd
import numpy as np

dataset = pd.read_csv(r'C:\Users\DELL\Desktop\ECU\Data mining\dataset1.csv')

dataset = dataset.replace(0, np.nan)

print("عدد القيم المفقودة في كل عمود:")
print(dataset.isnull().sum())

#print(dataset.head())
#print(dataset.describe())
#dataset.iloc[:,:] = dataset.iloc[:,:].replace(0,np.nan)
#print(dataset.isnull().sum())
print(dataset.dtypes)

numeric_median = dataset.select_dtypes(include=[np.number]).median()
dataset.fillna(numeric_median, inplace=True)
print(dataset.isnull().sum())
print(dataset.shape)

