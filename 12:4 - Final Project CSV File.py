#Sue Lyn Roberts
#December 4, 2024
#Final Project - Effects of Covid On Trade


import pandas as pd

df = pd.read_csv("/Users/suelyn/Downloads/covid.csv", sep = ",")

print()
print("Size = ", df.size)
print("----------------")

print()
print("Shape = ", df.shape)
print("----------------")

print()
print("Column Names = ", df.columns)
print("----------------")

#show all trading countries that covid affected
print()
ct=set(df["Country"])
print("All Countries Where Covid Affected Trade= ", ct)
print("----------------")

#show the differnet trade commodities/goods affected
print()
cm=set(df["Commodity"])
print("All Different Commodities Affected = ", cm)
print("----------------")

#show the different modes of trade transportation used by the countries
print()
tm=set(df["Transport_Mode"])
print("All Different Modes of Trade Transportation = ", tm)
print("----------------")

#show the gross values of the commodities traded
print()
val=set(df["Value"])
print("All Different Monetary Trade Values = ", val)
print("----------------")

