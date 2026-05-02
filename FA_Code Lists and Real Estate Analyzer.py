# Name: Fahad Aljashaami
# Assignment: Real Estate and Files
# Reflection:
# I liked working with the data and seeing the results print out.
# I struggled with reading the file and fixing the errors.
# I used readlines to import the data because it was simple and easy.
# I used 3 dictionaries in this assignment.
# 1. I learned how to read a CSV file in Python.
# 2. I learned how to calculate median without using built-in functions.


# Function to read file
def getDataInput():
    file = open(r"C:\Users\fahad\Downloads\RealEstateData.csv", "r")
    records = file.readlines()
    file.close()
    return records[1:]  # skip header


# Function to calculate median
def getMedian(priceList):
    priceList.sort()
    n = len(priceList)

    if n % 2 == 1:
        return priceList[n // 2]
    else:
        mid1 = priceList[n // 2]
        mid2 = priceList[n // 2 - 1]
        return (mid1 + mid2) / 2


# Main function
def main():

    records = getDataInput()

    priceList = []

    cityDict = {}
    zipDict = {}
    typeDict = {}

    # Loop through records
    for record in records:
        parts = record.strip().split(",")

        sCityFA = parts[1]
        sPropertyTypeFA = parts[7]
        sZipFA = parts[2]
        fPriceFA = float(parts[8])

        priceList.append(fPriceFA)

        # City totals
        if sCityFA in cityDict:
            cityDict[sCityFA] += fPriceFA
        else:
            cityDict[sCityFA] = fPriceFA

        # Zip totals
        if sZipFA in zipDict:
            zipDict[sZipFA] += fPriceFA
        else:
            zipDict[sZipFA] = fPriceFA

        # Property Type totals
        if sPropertyTypeFA in typeDict:
            typeDict[sPropertyTypeFA] += fPriceFA
        else:
            typeDict[sPropertyTypeFA] = fPriceFA

    # Calculations
    priceList.sort()

    minPrice = min(priceList)
    maxPrice = max(priceList)
    total = sum(priceList)
    avg = total / len(priceList)
    median = getMedian(priceList)

    # Output summary stats
    print("Minimum: ${:.2f}".format(minPrice))
    print("Maximum: ${:.2f}".format(maxPrice))
    print("Total: ${:.2f}".format(total))
    print("Average: ${:.2f}".format(avg))
    print("Median: ${:.2f}".format(median))

    # Output City Summary
    print("\nSummary by City")
    for city in cityDict:
        print(city, "${:.2f}".format(cityDict[city]))

    # Output Zip Summary
    print("\nSummary by Zip")
    for z in zipDict:
        print(z, "${:.2f}".format(zipDict[z]))

    # Output Property Type Summary
    print("\nSummary by Property Type")
    for t in typeDict:
        print(t, "${:.2f}".format(typeDict[t]))


# Run program
main()
