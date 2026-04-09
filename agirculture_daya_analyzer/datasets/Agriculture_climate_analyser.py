import pandas as pd
import matplotlib.pyplot as plt


# STEP 1: LOAD DATA

lemon = pd.read_csv("lemons.csv")
mango = pd.read_csv("mangoes.csv")
onion = pd.read_csv("onions.csv")
potato = pd.read_csv("potatoes.csv")
rain = pd.read_csv("rainfall.csv")
temp = pd.read_csv("temperature.csv")


# STEP 2: CLEAN LEMON DATA

lemon_df = lemon[lemon["Element"] == "Yield"]
lemon_df = lemon_df[["Year", "Value"]]
lemon_df.rename(columns={"Year": "YEAR", "Value": "lemon_yield"}, inplace=True)


# STEP 3: CLEAN MANGO DATA

mango_df = mango[mango["Element"] == "Yield"]
mango_df = mango_df[["Year", "Value"]]
mango_df.rename(columns={"Year": "YEAR", "Value": "mango_yield"}, inplace=True)


# STEP 4: CLEAN ONION DATA

onion_df = onion[onion["Element"] == "Yield"]
onion_df = onion_df[["Year", "Value"]]
onion_df.rename(columns={"Year": "YEAR", "Value": "onion_yield"}, inplace=True)


# STEP 5: CLEAN POTATO DATA

potato_df = potato[potato["Element"] == "Yield"]
potato_df = potato_df[["Year", "Value"]]
potato_df.rename(columns={"Year": "YEAR", "Value": "potato_yield"}, inplace=True)


# STEP 6: CLEAN RAIN DATA

rain_df = rain[["YEAR", "ANN"]].copy()
rain_df.rename(columns={"ANN": "rainfall"}, inplace=True)


# STEP 7: CLEAN TEMPERATURE DATA

temp_df = temp[["YEAR", "ANNUAL"]].copy()
temp_df.rename(columns={"ANNUAL": "temperature"}, inplace=True)


# STEP 8: MERGE ALL DATA

df = pd.merge(rain_df, temp_df, on="YEAR")
df = pd.merge(df, lemon_df, on="YEAR")
df = pd.merge(df, mango_df, on="YEAR")
df = pd.merge(df, onion_df, on="YEAR")
df = pd.merge(df, potato_df, on="YEAR")


# STEP 9: VIEW FINAL DATA
print(df.head())

# STEP 10: VIEW DATA IN SCATTERED CHART
plt.scatter(df["temperature"], df["lemon_yield"], label="Lemon")
plt.scatter(df["temperature"], df["mango_yield"], label="Mango")
plt.scatter(df["temperature"], df["onion_yield"], label="Onion")
plt.scatter(df["temperature"], df["potato_yield"], label="Potato")

plt.xlabel("Temperature")
plt.ylabel("Yield")
plt.title("Temperature vs Crop Yield")
plt.legend()
plt.show()
