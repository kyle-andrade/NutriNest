"""
# Author: Kyle Andrade
# Date: 03/10/2026
# Description:
    This program handles the ingredients in the file

    Functions in the program:
    * addNutrition
    * editNutrition
    * deleteNutrition
    * viewNutrition
# Functions in this program will use the fileHandler file to update the file.
"""

import fileHandler
import inputHandler


# Get Nutrition Data
def getNutrition(nutritionList):
    nutritionDictionary = []
    for nutrition in nutritionList:
        if nutrition not in nutritionDictionary:
            nutritionDictionary.append(nutrition)
    return nutritionDictionary

# Add Nutrition
def addNutrition(nutritionList, nutritionDictionary):
    """
    Adds Nutrition to file.
    Passes in the file to add to.
    Gets the nutrition dictionary to add to the file.
    """
    nutritionList.append(nutritionDictionary)
    print("Added nutrition to list")

# Edit Nutrition
def editNutrition(nutritionList, ingredientName):

    for nutrition in nutritionList:
        if nutrition["Ingredient Name"] == ingredientName:
            editField = inputHandler.promptEditNutritionData()

            if editField == "Ingredient Name":
                newIngredientName = inputHandler.editIngredientName()
                nutrition["Ingredient Name"] = newIngredientName

            elif editField == "Total Calories":
                newTotalCalories = inputHandler.editTotalCalories()
                nutrition["Total Calories"] = newTotalCalories

            elif editField == "Total Carbs":
                newTotalCarbs = inputHandler.editTotalCarbs()
                nutrition["Total Carbs"] = newTotalCarbs

            elif editField == "Total Protein":
                newTotalProtein = inputHandler.editTotalProtein()
                nutrition["Total Protein"] = newTotalProtein

            elif editField == "Total Fat":
                newTotalFat = inputHandler.editTotalFat()
                nutrition["Total Fat"] = newTotalFat

# Delete Nutrition
def deleteNutrition(nutritionList, nutritionName):

    for nutrition in nutritionList:
        if nutrition["Ingredient Name"].lower() == nutritionName.lower():
            confirm = input(f"Are you sure you want to delete {nutrition['Ingredient Name']}? (y/n): ")
            if confirm.lower() == "y":
                nutritionList.remove(nutrition)
                print(f"Nutrition: {nutrition['Ingredient Name']} was deleted")
            else:
                print(f"Nutrition was not deleted.")


# View Nutrition
def viewNutrition(nutritionList):
    """
    Views the nutrition in the CSV
    Returns the list or Ingredient names
    """
    data = []
    for nutrition in nutritionList:
        listMessage = (f"Ingredient Name: {nutrition["Ingredient Name"]}\n"
                       f"Nutrition Facts:\n"
                       f"    {nutrition["Total Calories"]} Total Calories\n"
                       f"    {nutrition["Total Carbs"]}g Total Carbs\n"
                       f"    {nutrition["Total Protein"]}g Total Protein\n"
                       f"    {nutrition["Total Fat"]}g Total Fat\n")
        data.append(listMessage)
        # print(nutrition["Ingredient Name"])
    return data

# Search Nutrition By Name
def searchNutritionByName(nutritionList, ingredientName):
    """
    Gets the nutrition list and the nutrition name.
    Checks to see if the searched nutrition matches any word(s) in the nutritionList.

    :param nutritionList:
    :param ingredientName:
    :return:
    """
    searchedWord = ingredientName.split(" ")
    matchedIngredient = []

    # Loops through the searched word(s)
    for word in searchedWord:
        # Loops through each nutrition name in the nutrition list
        for nutrition in nutritionList:
            # Loops through the individual words in the nutrition name
            # Checks if it has the name the user wants to search
            for nameSplit in nutrition["Ingredient Name"].split(" "):
                # If a word in the name matches the search, then print
                if nameSplit.lower() == word.lower():
                    # Checks if nutrition is already added to the matched nutrition
                    if nutrition not in matchedIngredient:
                        matchedIngredient.append(nutrition)

    # IF there are no matches
    if len(matchedIngredient) == 0:
        return []

    # One ingredient found
    elif len(matchedIngredient) == 1:
        return matchedIngredient

    # Multiple Matches
    else:
        print("The following ingredients were matched to your search: ")
        for ingredient in matchedIngredient:
            print(ingredient["Ingredient Name"])

        ingredientName = input("Please confirm the name of the ingredient: ")

        for ingredient in matchedIngredient:
            if ingredient["Ingredient Name"].lower() == ingredientName.lower():
                return[ingredient]

        return []


'''
Calculates the nutrition for each ingredient by the values in the nutrition/ingredient csv file
'''
def calculateNutrition(nutritionList, ingredientName):
    '''
    Calculates the nutrition for each ingredient by the values in the nutrition/ingredient csv file.
    Searches for the name in the file and adds to the nutrition facts.

    :param nutritionList:
    :param ingredientName:
    :return:
    """
    searchedWords = ingredientName.split(" ")
    matchedIngredient = []
    '''

    searchedWords = ingredientName.split(" ")
    matchedIngredient = []
    ingredientCalories = 0
    ingredientCarbs = 0
    ingredientProtein = 0
    ingredientFat = 0

    # Loops through the searched word(s)
    for searchedWord in searchedWords:
        # Loops through each nutrition name in the nutrition list
        for nutrition in nutritionList:
            # Loops through the individual words in the nutrition name
            # Checks if it has the name the user wants to search
            for nameSplit in nutrition["Ingredient Name"].split(" "):
                # If a word in the name matches the search, then print
                if nameSplit.strip().lower() == searchedWord.strip().lower():
                    # Checks if nutrition is already added to the matched nutrition
                    if nutrition not in matchedIngredient:
                        matchedIngredient.append(nutrition)

    # Checks for multiple results in the search
    if len(matchedIngredient) > 1:
        print("The following ingredient data was matched to your search: ")
        for nutrition in matchedIngredient:
            print(nutrition["Ingredient Name"])

        # Prompts the user to search again from the list
        ingredientName = input("Please enter ingredient name or 0 to return: ")

        # Checks if nutrition name is equal to the return
        if ingredientName != 0:
            # Searches again
            for nutrition in matchedIngredient:
                if nutrition["Ingredient Name"] == ingredientName:
                    print(nutrition["Ingredient Name"])
                    return nutrition["Total Calories"], nutrition["Total Carbs"], nutrition["Total Protein"], nutrition["Total Fat"]
        return None

    # If there is only one result
    elif len(matchedIngredient) == 1:
        print(matchedIngredient[0]["Ingredient Name"])
        return matchedIngredient[0]["Total Calories"], matchedIngredient[0]["Total Carbs"], matchedIngredient[0]["Total Protein"], matchedIngredient[0]["Total Fat"]

    # No matches
    else:
        print("No Ingredient matched to your search.")
        return None