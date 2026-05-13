#Name:               Emilio Santa
#Assignment:         Planetary Weights Dictionaries
#Reflection:         I liked the challenge of using dictionaries and pickling.
#                    I struggled the most with keep track of the data within the dictionaries.
#                    I rather enjoyed working with dictionaries and pickling and found it fascinating how data could be stored differently from how it was inputted.
#Things I learned:   I learned how dictionaries work and that you can store them within each other.
#                    I learned that you can control how the data is stored and can be presented.

import pickle

def getFloatFunction(sPromptInput):
    while True:
        try:
            fValue = float(input(sPromptInput))
            if fValue <= 0:
                print("Input must be a positive numeric value")
            else:
                return fValue
        except ValueError:
            print("Input must be a positive numeric value")


FILENAME = 'esPlanetaryWeights.db'

#Surface Gravity Factors
dictGravityFactors = {
    'Mercury': 0.38,
    'Venus':   0.91,
    'Moon':    0.165,
    'Mars':    0.38,
    'Jupiter': 2.34,
    'Saturn':  0.93,
    'Uranus':  0.92,
    'Neptune': 1.12,
    'Pluto':   0.066
                     }

def main():

#Opening up existing pickling file
    try:
        with open(FILENAME, 'rb') as f:
            dictPlanetHistory = pickle.load(f)

    except FileNotFoundError:
        print("File does not exist.")
        dictPlanetHistory = {}

#History prompt
    if dictPlanetHistory:
        while True:
            sSeeHistory = input("\nWould you like to see previous history? (Y/N) \n")
            if sSeeHistory.lower() == 'y':
                for name in dictPlanetHistory:
                    print(f"\n{name}, here are your weights on our Solar System's Planets.")
                    for planet in dictPlanetHistory[name]:
                        print(f"  Weight on {planet + ':':15s} {dictPlanetHistory[name][planet]:10,.2f}")
                break
            elif sSeeHistory.lower() == 'n':
                break
            else:
                print("Please enter (Y) or (N):")

#loop for unique name
    while True:
        sNameES = input("\nWhat is your name?(Press Enter to quit)\n")
        if sNameES == "":
            break
        isDuplicate = False
        for existingName in dictPlanetHistory:
            if sNameES.lower() == existingName.lower():
                print(f"'{sNameES}' already exists. Please enter a unique name.")
                isDuplicate = True
                break
        if isDuplicate:
            continue

#vaild float
#Shout out Py1 for the float function
        fEarthES = getFloatFunction("What is your weight: \n")

#Persons weight for loop
        dictPersonWeights = {}
        print(f"\n{sNameES}, here are your weights on our Solar System's Planets.")
        for planet in dictGravityFactors:
            fPlanetWeight = dictGravityFactors[planet] * fEarthES
            dictPersonWeights[planet] = fPlanetWeight
            print(f"  Weight on {planet + ':':15s} {fPlanetWeight:10,.2f}")

#Append history file
        dictPlanetHistory[sNameES] = dictPersonWeights
    with open(FILENAME, 'wb') as f:
        pickle.dump(dictPlanetHistory, f)


main()

