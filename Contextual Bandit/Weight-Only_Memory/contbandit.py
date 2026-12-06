import numpy as np

import pandas as pd

import random 

data = pd.read_csv(r"c:\Users\Rokas\Desktop\My stuff\Me learning stuff\Contextual Bandits\stickynotes.csv")
data[["warm", "sport_clothes", "morning", "bias"]] = data[["warm", "sport_clothes", "morning", "bias"]].astype(float)

print(data)

customers = []

bias_index = 1

if int(input("what is the temperature today ")) >= 20:
    temperature_index = 1
else:
    temperature_index = 0

for i in range(int(input("how many customers will there be today? "))):
    if int(input("what clothes is the customer wearing (write the index): sport clothes: 1, casual clothes: 2 ")) == 1:
        clothes_index = 1
    else:
        clothes_index = 0
    if int(input("what time is it? ")) <= 12:
        time_index = 1
    else:
        time_index = 0
    customer_preference = [temperature_index, clothes_index, time_index, bias_index]
    print(customer_preference)
    recommendation = random.choices(data["drink"], weights=np.maximum(0.01, data.iloc[:, 1:].to_numpy() @ np.array([temperature_index, clothes_index, time_index, 1])), k=1)[0]
    print("-----------------------")
    #print(recommendation)
    result = int(input(f" does the customer want {recommendation} if yes then:1 if no: 2 "))
    if result == 1:
        change = 0.1
    else:
        change = -0.1
    row = data.index[data["drink"] == recommendation][0]

    if clothes_index == 1:
        data.loc[row, "sport_clothes"] += change
    if temperature_index == 1:
        data.loc[row, "warm"] += change
    if time_index == 1:
        data.loc[row, "morning"] += change
    if bias_index == 1:
        data.loc[row, "bias"] += change

data.to_csv(r"c:\Users\Rokas\Desktop\My stuff\Me learning stuff\Contextual Bandits\stickynotes.csv", index=False)
