# Author: Kyle Andrade
# Date: 02/26/2026
# Description:
# Option to Upload a CSV with Recipes or Start a New Recipe Book
# Add | Edit | Delete Recipes
# Save Recipes to CSV
# Search Recipes by Ingredient and Name
# Scale Recipes (serve 2 --> serve 6)
# Categorize by meal category
# Generate Shopping Lists
# Visualize Nutritional Breakdown
# Save Favorites

# IMPORTS #
import fileHandler
import nutritionHandler
import recipeHandler


# Get Choice
def wrongChoice(choice, minChoice, maxChoice):
    """
    If the wrong choice, returns true
    """
    # Choice is out of range, Returns True
    if choice < minChoice or choice > maxChoice:
        return True
    # Choice is in range, Returns False
    else:
        return False

# Check Input
def checkInput(inputType, userInput):
    """
    Checks the user input to ensure that it is of the correct type needed.
    Gets the Input Type of either String, Integer, Float, or Boolean
    Attempts to convert the User Input to type needed.
    If invalid input, it will return 0 for Integer and Float or False for Boolean
    :param inputType:
    :param userInput:
    :return:
    """

    if inputType == "String":
        return userInput
    elif inputType == "Integer":
        try:
            return int(userInput.strip())
        except ValueError:
            print("Invalid number, please enter a valid Integer.")
            return int(0)
    elif inputType == "Float":
        try:
            return float(userInput.strip())
        except ValueError:
            print("Invalid number, please enter a valid Decimal number.")
            return 0.0
    elif inputType == "Boolean":
        try:
            return bool(userInput.strip())
        except ValueError:
            print("Invalid, please enter either True or False. ")
            return False

    return None


# Return to Main Menu
def returnToMainMenu():
    """
    Returns to the main menu
    """
    print("Returning to Main Menu")

# Main Menu
def getMainMenuChoice():
    """
    Gets Choice
    Returns Choice

    Methods for choice:
    1) Recipe Management
    2) Search and Sort
    3) Meal Planning and Tools
    4) Favorites
    5) Save File
    6) Exit Program
    """

    selection = 0
    while wrongChoice(selection, 1, 7):
        print("Main Menu:")
        print("1) Recipe Management")
        print("2) Nutrition Management")
        print("3) Search and Sort")
        print("4) Meal Planning and Tools")
        print("5) Favorites")
        print("6) Save File")
        print("7) Exit")
        selection = checkInput("Integer", input("Please select an option: "))

    return selection

# 1) Recipe Management
def recipeManagementChoice():
    """
    Gets Choice
    Returns Choice

    Recipe Management:
    1) View All Recipes
    2) Add Recipe
    3) Edit Recipe
    4) Delete Recipe
    5) Go Back to Main Menu
    """

    selection = 0
    while wrongChoice(selection, 1, 5):
        print("Recipe Management:")
        print("1) View All Recipes")
        print("2) Add Recipe")
        print("3) Edit Recipe")
        print("4) Delete Recipe")
        print("5) Return to Main Menu")
        selection = checkInput("Integer", input("Please select an option: "))

    return selection

# 1.1) View All Recipes
def viewAllRecipes(recipeList):
    recipeHandler.viewRecipes(recipeList)

# 1.2) Add Recipe
def addRecipe(recipeList, nutritionList):
    recipeName = input("Please enter recipe name: ")
    recipeCategory = input("Please enter recipe category: ")
    recipeIngredients = input("Please enter the recipe ingredients: ")
    recipeServings = input("Please enter the recipe servings: ")
    favoriteRecipe = input("Is this a favorite recipe? Please enter 'y' or 'n': ")

    """
    totalCalories = input("Please enter the total calories: ")
    totalCarbs = input("Please enter the total carbs: ")
    totalProtein = input("Please enter the total protein: ")
    totalFat = input("Please enter the total fat: ")
    """

    totalCalories,totalCarbs,totalProtein,totalFat,notFound = (
        recipeHandler.getNutritionForRecipe(recipeList, nutritionList, recipeIngredients))

    # Getting the data if not found
    if len(notFound) > 0:
        print(f"There were ingredients that were not found in the nutrition file: {notFound}")
        for nutritionIngredient in notFound:
            addNutritionDataWithName(nutritionList, nutritionIngredient)

        totalCalories, totalCarbs, totalProtein, totalFat, notFound = (
            recipeHandler.getNutritionForRecipe(recipeList, nutritionList, recipeIngredients))




    recipeDictionary = {
        "Recipe Name": recipeName,
        "Recipe Category": recipeCategory,
        "Recipe Ingredients": recipeIngredients,
        "Recipe Servings": recipeServings,
        "Favorite Recipe": favoriteRecipe,
        "Total Calories": str(totalCalories),
        "Total Carbs": str(totalCarbs),
        "Total Protein": str(totalProtein),
        "Total Fat": str(totalFat),
    }

    recipeHandler.addRecipe(recipeList, recipeDictionary)


# 1.3) Edit Recipe
def editRecipe(recipeList, nutritionList):

    recipeName = input("Please enter recipe name: ")
    # Search for recipe
    # TODO Fix the search for recipe to ensure that it exists
    # If recipe name exists, print the ingredients
    # If recipe does not exist, print error
    recipe = recipeHandler.searchRecipeByName(recipeList, recipeName)
    if recipe is None:
        return
    print(recipe)
    recipeHandler.editRecipe(recipeList, recipe, "y", nutritionList)

# Edit Data
def promptEditData():

    print("Available options to edit: 'Recipe Name', 'Recipe Category', 'Recipe Ingredients', 'Recipe Servings', and 'Favorite Recipe'")
    editData = input("Please enter what value you would like to edit: ")
    return editData
def promptEditNutritionData():
    print("Available options to edit: 'Ingredient Name', 'Total Calories', 'Total Carbs', 'Total Protein', 'Total Fat'")
    editData = input("Please enter what value you would like to edit: ")
    return editData

# Edit Recipe Name
def editRecipeName():

    newName = input("Please enter the new recipe name: ")
    return newName

# Edit Recipe Category
def editRecipeCategory():

    newCategory = input("Please enter the new recipe category: ")
    return newCategory

# Edit Recipe Ingredients
def editRecipeIngredients():

    print("Warning!  This will update ALL of the ingredients.")
    newIngredients = input("Please enter the new ingredients: ")
    return newIngredients

# editRecipeServings
def editRecipeServings():

    newServings = input("Please enter the new servings: ")
    return newServings

# Edit Favorite Recipe
def editFavoriteRecipe():

    favorite = input("Is this a favorite recipe? (y/n): ")
    return favorite

# 1.4) Delete Recipe
def deleteRecipe(recipeList):

    recipeName = input("Please enter recipe name: ")
    recipeHandler.deleteRecipe(recipeList, recipeName)
    # Search for Recipe
    # If recipe name exists, print the recipe and prompt the user to delete the recipe
    # If recipe name does not exist, print error

# 2) Nutrition Management
def nutritionManagementChoice():
    """
    Nutrition Management Choice
    Gets Choice
    Returns Choice

    1) View All Nutrition Data
    2) Add New Nutrition Data
    3) Edit Nutrition Data
    4) Delete Nutrition Data
    5) Return to Main Menu
    """

    selection = 0
    while wrongChoice(selection, 1, 5):
        print("Nutrition Management Menu")
        print("1) View All Nutrition Data")
        print("2) Add New Nutrition Data")
        print("3) Edit Nutrition Data")
        print("4) Delete Nutrition Data")
        print("5) Return to Main Menu")
        selection = checkInput("Integer",input("Please select an option: "))

    return selection

# 2.1) View All Nutrition Data
def viewAllNutritionData(nutritionList):
    """
    Views and returns all nutritional data
    """
    for nutrition in nutritionHandler.viewNutrition(nutritionList):
        print(nutrition)

# 2.2) Add New Nutrition Data
def addNutritionData(nutritionList):
    """
    Adds a new nutrition data
    """
    ingredientName = input("Please enter ingredient name: ")

    totalCalories = input("Please enter the total calories: ")
    totalCarbs = input("Please enter the total carbs: ")
    totalProtein = input("Please enter the total protein: ")
    totalFat = input("Please enter the total fat: ")

    nutritionDictionary = {
        "Ingredient Name": ingredientName,
        "Total Calories": totalCalories,
        "Total Carbs": totalCarbs,
        "Total Protein": totalProtein,
        "Total Fat": totalFat,
    }

    nutritionHandler.addNutrition(nutritionList, nutritionDictionary)

# Add Nutrition Data with Name
def addNutritionDataWithName(nutritionList, nutritionName):
    """
    Adds a new nutrition data
    """
    ingredientName = nutritionName
    totalCalories = input(f"Please enter the total calories for {nutritionName}: ")
    totalCarbs = input(f"Please enter the total carbs for {nutritionName}: ")
    totalProtein = input(f"Please enter the total protein for {nutritionName}: ")
    totalFat = input(f"Please enter the total fat for {nutritionName}: ")

    nutritionDictionary = {
        "Ingredient Name": ingredientName,
        "Total Calories": totalCalories,
        "Total Carbs": totalCarbs,
        "Total Protein": totalProtein,
        "Total Fat": totalFat,
    }

    nutritionHandler.addNutrition(nutritionList, nutritionDictionary)

# 2.3) Edit Nutrition Data
def editNutritionData(nutritionList):
    """
    Edit the Nutrition Data
    """
    nutritionName = input("Please enter ingredient name: ")

    nutritionHandler.editNutrition(nutritionList, nutritionName)

# Edit Ingredient Name
def editIngredientName():

    newName = input("Please enter the new ingredient name: ")
    return newName

# Edit Total Calories
def editTotalCalories():

    newCalories = input("Please enter the new total calories: ")
    return newCalories

# Edit Total Calories
def editTotalCarbs():

    newCarbs = input("Please enter the new total carbs: ")
    return newCarbs

# Edit Total Fat
def editTotalFat():

    newFat = input("Please enter the new total fat: ")
    return newFat

# Edit Total Protein
def editTotalProtein():

    newProtein = input("Please enter the new total protein: ")
    return newProtein

# 2.4) Delete Nutrition Data
def deleteNutritionData(nutritionList):
    """
    Delete Nutrition Data
    """
    nutritionName = input("Please enter recipe name: ")
    nutritionHandler.deleteNutrition(nutritionList, nutritionName)


# TODO 3) Search and Sort
def searchSortMenu():
    """
    Search and Sort Recipe Menu
    Gets Choice
    Returns Choice

    1) View All Recipes
    2) View All Nutrition Data
    3) Search Recipes by Name
    4) Search Nutrition by Name
    5) Search recipe by Ingredients
    6) View Recipes by Name Alphabetically
    7) Search Recipes by Category
    8) View Recipes by Category
    9) Return to Main Menu
    """

    selection = 0
    while wrongChoice(selection, 1, 9):
        print("Search and Sort Menu")
        print("1) View All Recipes")
        print("2) View All Nutrition Data")
        print("3) Search Recipe by Name")
        print("4) Search Nutrition by Name")
        print("5) Search Recipe by Ingredients")
        print("6) View Recipes by Name Alphabetically")
        print("7) Search Recipes by Category")
        print("8) View Recipes by Category")
        print("9) Return to Main Menu")
        selection = checkInput("Integer", input("Please select an option: "))

    return selection

# 3.3) Search Recipe by Name
def searchRecipeByName(recipeList):
    """
    Search Recipe by Name
    Shows the recipes that were found that has the same word(s) in it
    User selects a recipe and can see ingredients in the recipe
    """

    recipeName = input("Please enter recipe name: ")
    recipe = recipeHandler.searchRecipeByName(recipeList, recipeName)
    if recipe is None:
        return
    ingredients = recipe[0]["Recipe Ingredients"].split(",")

    print(f"Recipe Name: {recipe[0]["Recipe Name"]}")
    print(f"Recipe Category: {recipe[0]["Recipe Category"]}")
    print("Recipe Ingredients:")
    for ingredient in ingredients:
        print(f"    - {ingredient.strip()}")
    print("Nutrition Facts:")
    print(f"    - Total Calories: {recipe[0]['Total Calories']}")
    print(f"    - Total Carbs: {recipe[0]['Total Carbs']}g")
    print(f"    - Total Protein: {recipe[0]['Total Protein']}g")
    print(f"    - Total Fat: {recipe[0]['Total Fat']}g")


    # IF recipe name is found, print all the ingredients that have the word/words in the name
        # IF no recipes found, shows error and returns back to search
        # IF recipes found, user selects a recipe
            # When recipe is selected, show the ingredients in the recipe
    # If recipe name is not found, show error
    # Allow user to exit the search and will return to the previous menu

# 3.4) Search Nutrition by Name
def searchNutritionDataName(nutritionList):
    """
    Search Nutrition Data by Name
    Shows the nutrition facts that were found for the ingredient
    User selects the ingredient to see the full nutrition data about it.
    """

    nutritionName = input("Please enter nutrition name: ")
    nutrition = nutritionHandler.searchNutritionByName(nutritionList, nutritionName)

    print(f"Ingredient Name: {nutrition[0]['Ingredient Name']}")
    print(f"    Total Calories: {nutrition[0]["Total Calories"]}")
    print(f"    Total Carbs: {nutrition[0]["Total Carbs"]}g")
    print(f"    Total Protein: {nutrition[0]["Total Protein"]}g")
    print(f"    Total Fat: {nutrition[0]["Total Fat"]}g")
    print()

    # Remove
    # print(nutritionHandler.searchNutritionByName(nutritionList, nutritionName))

# 3.5) Search Recipes by Ingredients
def searchRecipeByIngredients(recipeList):
    """
    Search Recipe by Ingredients
    Shows the recipes that were found to have the ingredient in it
    """

    ingredient = input("Please enter an ingredient to search for: ")
    recipeHandler.searchRecipeByIngredient(recipeList, ingredient)
    # Searches through the recipes to find the ingredient
        # Displays all recipe names with that ingredient.
        # If none is found, gives error and returns to previous menu

# 3.6) View Recipes by Name Alphabetically
def viewRecipesAlphabetically(recipeList):
    """
    Sorts the Recipes Alphabetically
    Returns the Recipes to the User
    """

    print("View Recipes Alphabetically")
    print(recipeHandler.viewRecipeAlphabetically(recipeList))
    # Sorts Recipes alphabetically and lets the user view them

# 3.7) Search Recipes by Category
def searchRecipesCategory(recipeList):
    """
    Sorts the recipes by Category
    Returns the recipes sorted by Category to the user
    """

    print("Search Recipes by Category")
    recipeCategory = input("Please enter the Recipe Category to search for: ")

    print(recipeHandler.searchRecipesCategory(recipeList, recipeCategory))
    # Categorize the recipes by the Category and lets the user view them

# 3.8) View Recipes by Category
def viewRecipesCategory(recipeList):
    """
    Recipes get sorted by the Category
    """
    print("View Recipes by Category")
    for recipe in recipeHandler.viewRecipesCategory(recipeList):
        print(recipe)

# TODO 4) Meal Planning and Tools
def mealPlanningToolsMenu():
    """
    Search and Sort Recipe Menu
    Gets Choice
    Returns Choice

    1) View Recipes by Meal Category
    2) Scale Recipe
    3) Generate Shopping List
    4) Go Back to Main Menu
    """

    selection = 0
    while wrongChoice(selection, 1, 4):
        print("Meal Planning and Tools Menu")
        print("1) View Recipes by Category")
        #print("2) Scale Recipe")
        #print("3) Generate Shopping List")
        print("2) Go Back to Main Menu")
        selection = checkInput("Integer", input("Please select an option: "))

    return selection

# TODO 4.1) View Recipes by Category

# TODO 4.2) Scale Recipe
def scaleRecipe(recipeList):
    """
    Scales the Recipes
    Gets the recipe that the user wants to scale.
    Gets the amount of people that the user wants to scale it to.
        - This can be greater or less than the meal servings in the CSV file.
        - Will calculate the ingredients needed based on the number provided by the user and the number of servings in the file.
    Will return the following data
        - Name of Recipe
        - Amount of Servings
        - The updated ingredients to make the meaL
    """
    print("Scale Recipe")
    recipeName = input("Please enter recipe name to scale: ")
    recipeHandler.getRecipe(recipeList)
    servings = recipeList[recipeName]["Recipe Servings"]
    print(f"{recipeList["Recipe Name"]} is currently for {servings}")
    scale = input("What would you like to scale the recipe to? ")
    print(f"Scaling {recipeName} to {scale}")


# TODO 4.3) Generate Shopping List
def generateShoppingList(recipeList):
    """
    Generates the Shopping List
    This will generate a list of MINIMUM ingredients that the user will have to purchase to make the various meal(s)
    The user will input the recipe(s) that they would like to make for any given period of time.
    The user will have the ability to scale each recipe
    Will return the following data for each recipe given
        - Name of Recipe
        - Amount of Servings
        - The updated ingredients to make the meal
    Will also return the following data
        - Total meals planned
        - Total servings planned
        - The total ingredients needed for the shopping list
    User may have the additional option to save/print the shopping list as a .txt file.
    """
    # Dictionary to save the ingredients, key is the name and has a value of amount type
    # { bread: 1 slice }
    # { salt: 1 tbsp }

    # moreRecipes allows for it to continue if True
    moreRecipes = True
    # Used for searching the recipes
    search = ""
    # Stores the recipes wanted for the shopping list
    recipes = []
    ingredients = []

    print("Generate Shopping List")
    while moreRecipes:
        search = input("Please enter a recipe name or 0 to exit: ")
        if search == "0":
            moreRecipes = False
            break

        recipeName = recipeHandler.searchRecipeByName(recipeList, search)
        if recipeName is None:
            return
        recipes.append(recipeName)

    # Loops through the recipes for the shopping list
    # COMPLETE!!!



# TODO 5) Favorites
def favoritesMenu():
    """
    View Favorites Menu
    Gets Choice
    Returns Choice

    1) View Favorites
    2) Add Favorites
    3) Remove Favorites
    4) Go Back to Main Menu
    """

    selection = 0
    while wrongChoice(selection, 1, 4):
        print("Favorites Menu")
        print("1) View Favorites")
        print("2) Add Favorites")
        print("3) Remove Favorites")
        print("4) Go Back to Main Menu")
        selection = checkInput("Integer", input("Please select an option: "))

    return selection


# TODO 5.1) View Favorites
def viewFavorites(recipeList):
    """
    Views Favorite Menu
    Returns the full favorites list
    """
    favoriteRecipes = []
    for recipe in recipeList:
        if recipe['Favorite Recipe'] == 'y':
            favoriteRecipes.append(recipe['Recipe Name'])

    if favoriteRecipes == []:
        print("No Favorite Recipes Available")
    for recipe in favoriteRecipes:
        print(recipe)

# TODO 5.2) Add Favorites
def addFavorites(recipeList):
    """
    Adds Favorites
    User inputs the recipe to add to the favorites list
    If recipe is not found, return an error
    """
    recipe = input("Please enter the recipe you would like to make a favorite: ")
    matchedRecipe = recipeHandler.searchRecipeByName(recipeList, recipe)
    if matchedRecipe is None:
        return

    for recipe in recipeList:
        if recipe["Recipe Name"] == matchedRecipe[0]["Recipe Name"]:
            recipe["Favorite Recipe"] = 'y'
            print(f"{recipe["Recipe Name"]} was found and was added to the favorites list.")

# TODO 5.3) Remove Favorites
def removeFavorites(recipeList):
    """
    Remove Favorites
    User inputs the recipe to remove from the favorites list
    If recipe is not found in the recipe, return an error
    """
    recipe = input("Please enter the recipe you would like to remove from favorites: ")
    matchedRecipe = recipeHandler.searchRecipeByName(recipeList, recipe)
    if matchedRecipe is None:
        return

    for recipe in recipeList:
        if recipe["Recipe Name"] == matchedRecipe[0]["Recipe Name"]:
            recipe["Favorite Recipe"] = 'n'
            print(f"{recipe["Recipe Name"]} was found and was removed from the favorites list.")

# TODO 6) Save File
def saveFile(fileName, recipes):
    fileHandler.save_CSV(fileName, recipes)

# TODO 7) Exit Program
def exitProgram(fileName, recipes):
    print("Saving File...")
    fileHandler.save_CSV(fileName, recipes)
    print("Exiting Program")