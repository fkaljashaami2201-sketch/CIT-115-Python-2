# Name: Fahad Aljashaami
# Assignment: Planetary Weights Dictionaries
#
# Reflection:
# What did you like about this assignment?
# I liked learning how gravity changes weight on different planets.
# What did you struggle with?
# I struggled at first with understanding dictionaries and saving data with pickle.
# How did you like working with dictionaries and pickling concepts?
# I liked using dictionaries because they help organize planet data clearly,
# and pickling was interesting because it allows the program to save data.
# Share exactly 2 things you learned on this assignment:
# 1. I learned how to use dictionaries to store and access planet gravity values.
# 2. I learned how to save and load data using pickle files.

import pickle

def main():
    try:
        fileFA = open("FAPlanetaryWeights.db", "rb")
        dictPlanetHistoryFA = pickle.load(fileFA)
        fileFA.close()
    except:
        dictPlanetHistoryFA = {}

    dictPlanetsFA = {
        "Mercury": 0.38,
        "Venus": 0.91,
        "Moon": 0.165,
        "Mars": 0.38,
        "Jupiter": 2.34,
        "Saturn": 0.93,
        "Uranus": 0.92,
        "Neptune": 1.12,
        "Pluto": 0.066
    }

    sHistoryChoiceFA = input("Would you like to see the history y/n: ")

    while True:

        sNameFA = input("What is your name (enter key to quit): ")

        if sNameFA == "":
            break

        fWeightFA = float(input("What is your weight: "))

        print(f"\n{sNameFA}, here are your weights on our Solar System's planets.\n")

        for planet, gravity in dictPlanetsFA.items():
            fPlanetWeightFA = fWeightFA * gravity
            print(f"Weight on {planet}: {fPlanetWeightFA:10.2f}")

        dictPlanetHistoryFA[sNameFA] = fWeightFA

    fileFA = open("FAPlanetaryWeights.db", "wb")
    pickle.dump(dictPlanetHistoryFA, fileFA)
    fileFA.close()

main()
