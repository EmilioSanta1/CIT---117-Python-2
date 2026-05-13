#Name:               Emilio Santa
#Assignment:         Lists and Real Estate Analyzer Using Files
#Reflection:         In this assignment I liked using a separate file and organizing it. It is very similar to a project I am working on.
#                    The biggest struggle I had with this assignment was keep up with the indexing as I progressed.
#                    I used the full file path to import this file and I used this approach because I did not want to move csv to the same directory.
#                    For this assignment I used a total of 2 dictionaries.
#Things I learned in this assignment:
#                    I learned after an hour of searching how one indexing error can throw off the entirety of your results.
#                    I also learned the utility lists and dictionaries when it comes to tearing apart records.



#Functions

#Returns a list
def getDataInput():

#I used the file path I have and didn't want change it
#If it was in the same directory, I would have used just the file name
    sFileNameES = "C:\\Users\\trini\\Downloads\\RealEstateData.csv"
    lstRecordsES = []

    with open(sFileNameES, 'r') as fileES:
        for lineES in fileES:
            lineES = lineES.strip()
            lstRecordsES.append(lineES)

    if len(lstRecordsES) > 0:
        lstRecordsES.pop(0)

    return lstRecordsES


#returns the median value as float
def getMedian(iListES):
    iListSortedES = sorted(iListES)
    iCountES = len(iListSortedES)

    if iCountES == 0:
        return 0.0

    if iCountES % 2 == 1:
        iMiddleES = iCountES // 2
        return float(iListSortedES[iMiddleES])
    else:
        iMiddleES = iCountES // 2
        fMedianES = (iListSortedES[iMiddleES] + iListSortedES[iMiddleES - 1]) / 2
        return float(fMedianES)


#Main function
def main():
    lstRecordsES = getDataInput()

    lstPricesES = []

    dCityTotalsES = {}
    dTypeTotalsES = {}

    for sRecordES in lstRecordsES:
#Splitting record with string methods
        sPartsES = sRecordES.split(",")

#Extracting specified fields
        sCityES = sPartsES[1].strip()
        sTypeES = sPartsES[7].strip()
        fPriceES = float(sPartsES[8].strip())


#Add to price list
        lstPricesES.append(fPriceES)

#City totals
        if sCityES in dCityTotalsES:
            dCityTotalsES[sCityES] += fPriceES
        else:
            dCityTotalsES[sCityES] = fPriceES

#Property type totals
        if sTypeES in dTypeTotalsES:
            dTypeTotalsES[sTypeES] += fPriceES
        else:
            dTypeTotalsES[sTypeES] = fPriceES

#Sort prices
    lstPricesES.sort()

#Calculates
    fMinES = min(lstPricesES)
    fMaxES = max(lstPricesES)
    fTotalES = sum(lstPricesES)
    fAvgES = fTotalES / len(lstPricesES)
    fMedianES = getMedian(lstPricesES)

#Outputs
    print(f"{'Minimum':<15s} {fMinES:>15,.2f}")
    print(f"{'Maximum':<15s} {fMaxES:>15,.2f}")
    print(f"{'Sum':<15s} {fTotalES:>15,.2f}")
    print(f"{'Average':<15s} {fAvgES:>15,.2f}")
    print(f"{'Median':<15s} {fMedianES:>15,.2f}")

    print("\nSummary by Property Type:")
    for sTypeES, fTotalTypeES in dTypeTotalsES.items():
        print(f"{sTypeES:<15s} {fTotalTypeES:>15,.2f}")

    print("\nSummary by City:")
    for sCityES, fTotalCityES in dCityTotalsES.items():
        print(f"{sCityES:<15s} {fTotalCityES:>15,.2f}")


main()
