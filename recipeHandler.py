"""
# Author: Kyle Andrade
# Date: 03/10/2026
# Description:
    This program handles the recipes in the file

    Functions in the program:
    * addRecipe
    * editRecipe
    * deleteRecipe
    * viewRecipe
# Functions in this program will use the fileHandler file to update the file.
"""
import calculationHandler
import fileHandler
import inputHandler
import nutritionHandler


# TODO Get Recipe
def getRecipe(recipeList):
    recipeDictionary = []
    for recipe in recipeList:
        if recipe not in recipeDictionary:
            recipeDictionary.append(recipe)
    return recipeDictionary

# TODO Add Recipe
def addRecipe(recipeList, recipeDictionary):
    """
    Adds Recipe to file.
    Passes in the file to add to.
    Gets the recipe dictionary to add to the file.
    """
    recipeList.append(recipeDictionary)
    print("Added recipe to list")


# TODO Edit Recipe
def editRecipe(recipeList, recipeName, needEditField, nutritionList):

    for recipe in recipeList:
        if recipe["Recipe Name"] == recipeName[0]["Recipe Name"]:
            editField = ""

            if needEditField == "y":
                editField = inputHandler.promptEditData()

            if editField == "Recipe Name":
                newRecipeName = inputHandler.editRecipeName()
                recipe["Recipe Name"] = newRecipeName

            elif editField == "Recipe Category":
                newRecipeCategory = inputHandler.editRecipeCategory()
                recipe["Recipe Category"] = newRecipeCategory

            elif editField == "Recipe Ingredients":
                newRecipeIngredients = inputHandler.editRecipeIngredients()
                recipe["Recipe Ingredients"] = newRecipeIngredients
                getNutritionForRecipe(recipeList, nutritionList, newRecipeIngredients)

            elif editField == "Recipe Servings":
                newRecipeServings = inputHandler.editRecipeServings()
                recipe["Recipe Servings"] = newRecipeServings

            elif editField == "Favorite Recipe":
                newFavorite = inputHandler.editFavoriteRecipe()
                recipe["Favorite Recipe"] = newFavorite

            else:
                continue

# TODO Delete Recipe
def deleteRecipe(recipeList, recipeName):

    for recipe in recipeList:
        if recipe["Recipe Name"] == recipeName:
            confirm = input(f"Are you sure you want to delete {recipe['Recipe Name']}? (y/n): ")
            if confirm.lower() == "y":
                recipeList.remove(recipe)
                print(f"Recipe: {recipe['Recipe Name']} was deleted")
            else:
                print(f"Recipe was not deleted.")


# TODO View Recipes
def viewRecipes(recipeList):
    """
    Views the recipes in the CSV
    Returns the list or recipe names
    """
    for recipe in recipeList:
        ingredients = recipe["Recipe Ingredients"].split(",")
        message = f"{recipe["Recipe Name"]} with ingredients: "

        for i, ingredient in enumerate(ingredients):
            message += f"{ingredient.strip()}"
            if i < len(ingredients) - 1:
                message += ", "

        message += f"\nServings: {recipe['Recipe Servings']}"

        message += (f"\nNutrition Facts: \n"
                    f"Total Calories {recipe['Total Calories']}\n"
                    f"Total Carbs {recipe['Total Carbs']}g\n"
                    f"Total Protein {recipe['Total Protein']}g\n"
                    f"Total Fat {recipe['Total Fat']}g\n")
        print(message)


# TODO Search Recipe By Name
def searchRecipeByName(recipeList, recipeName):
    """
    Gets the recipe list and the recipe name.
    Checks to see if the searched recipe matches any word(s) in the recipeList.
    Search number can only be a value of 1 or 2.
    Search number default is 1.
    If search number is 1 then it goes through the first search.
    If search number is 2 then it goes through the second search and will only display
        an error message or one recipe.

    :param recipeList:
    :param recipeName:
    :return:
    """
    searchedWord = recipeName.split(" ")
    matchedRecipes = []

    # First Search
    # Loops through the searched word(s)
    for word in searchedWord:
        # Loops through each recipe name in the recipe list
        for recipe in recipeList:
            # Loops through the individual words in the recipe name
            # Checks if it has the name the user wants to search
            for nameSplit in recipe["Recipe Name"].split(" "):
                # If a word in the name matches the search, then print
                if nameSplit.lower() == word.lower():
                    # Checks if recipe is already added to the matched recipes
                    if recipe not in matchedRecipes:
                        matchedRecipes.append(recipe)

    # IF there are no matches
    if len(matchedRecipes) == 0:
        print("No recipes were found")
        return

    # One recipe matched
    elif len(matchedRecipes) == 1:
        return matchedRecipes

    # Multiple matches
    else:
        print("The following recipes were matched to your search: ")

        for recipe in matchedRecipes:
            print(recipe["Recipe Name"])

        recipeName = input("Please confirm the name of the recipe: ")

        for recipe in matchedRecipes:
            if recipe["Recipe Name"].lower() == recipeName.lower():
                return[recipe]

        print("No recipes were found")
        return


# TODO Search Recipe By Ingredient
def searchRecipeByIngredient(recipeList, ingredient):
    """
    Gets the recipe list and the ingredient name.
    Checks to see if the searched ingredient matches any word(s) in the recipeList.

    :param recipeList:
    :param ingredient:
    :return:
    """
    searchedWord = ingredient.split(" ")
    matchedRecipes = []

    # Loops through the searched word(s)
    for word in searchedWord:
        # Loops through each recipe name in the recipe list
        for recipe in recipeList:
            # Loops through the individual words in the ingredients
            # Checks if it has the ingredient the user wants to search
            for ingredientSplit in recipe["Recipe Ingredients"].split(","):
                # If a word in the ingredient matches the search, then print
                if ingredientSplit.strip().lower() == word.lower() or word.strip().lower() in ingredientSplit.strip().lower():
                    # Checks if recipe is already added to the matched recipes
                    if recipe not in matchedRecipes:
                        matchedRecipes.append(recipe)

    # No matches
    if len(matchedRecipes) == 0:
        print("No recipes were found")
        return

    # One match
    elif len(matchedRecipes) == 1:
        recipe = matchedRecipes[0]
        print(f"Found: {recipe['Recipe Name']}")
        print("Ingredients:")
        print(recipe["Recipe Ingredients"])

    # multiple matches
    else:
        print("The following recipes matched to your search: ")
        for recipe in matchedRecipes:
            ingredients = recipe["Recipe Ingredients"].split(",")
            message = f"{recipe["Recipe Name"]} with ingredients: "

            for i, ingredient in enumerate(ingredients):
                message += f"{ingredient.strip()}"
                if i < len(ingredients) - 1:
                    message += ", "

            print(message)

def viewRecipeAlphabetically(recipeList):
    sortedRecipeList = []
    for recipe in recipeList:
        sortedRecipeList.append(recipe["Recipe Name"])
    sortedRecipeList.sort(key = str.lower)
    return sortedRecipeList

def searchRecipesCategory(recipeList, recipeCategory):
    sortedRecipeList = []
    for recipe in recipeList:
        if recipe["Recipe Category"] == recipeCategory:
            sortedRecipeList.append(recipe["Recipe Name"])
    sortedRecipeList.sort(key = str.lower)
    return sortedRecipeList

def viewRecipesCategory(recipeList):
    sortedRecipeList = []
    for recipe in recipeList:
        sortedRecipeList.append(f"Recipe {recipe["Recipe Name"]}, is in {recipe["Recipe Category"]}")
    sortedRecipeList.sort(key = str.lower)
    return sortedRecipeList



# TODO Get Nutrition For Recipe
def getNutritionForRecipe(recipeList, nutritionList, recipeIngredients):
    """
    Gets the recipe ingredients.
    Loops through the ingredients and corrects/updates each nutrition fact based on the data in the nutrition file

    Checks to see if the searched ingredient matches any word(s) in the recipeList.

    :param recipeList:
    :param nutritionList:
    :param recipeIngredients:
    :return:
    """
    #ingredientList = recipeIngredients.split(",")
    nutritionDictionary = nutritionHandler.getNutrition(nutritionList)
    ingredientNameDictionary = []
    recipeDictionary = getRecipe(recipeList)
    ingredients = []
    ingredientsNotFound = []
    totalCalories = 0
    totalCarbs = 0
    totalProtein = 0
    totalFat = 0

    if recipeIngredients.strip() == "":
        return 0, 0, 0, 0, []


    for ingredient in recipeIngredients.split(","):
        ing = ingredient.strip()
        if ing:
            ingredients.append(ing)

    for ingredient in ingredients:
        part = ingredient.lower().split()

        try:
            amount = float(part[0])
            name = " ".join(part[1:]).strip().lower()
        except:
            amount = 1
            name = ingredient.lower().strip()

        data = findNutritionByName(nutritionList, name)

        if data:
            try:
                totalCalories += amount * float(data.get("Total Calories", 0))
                totalCarbs += amount * float(data.get("Total Carbs", 0))
                totalProtein += amount * float(data.get("Total Protein", 0))
                totalFat += amount * float(data.get("Total Fat", 0))
            except:
                ingredientsNotFound.append(ingredient)
        else:
            ingredientsNotFound.append(ingredient)
    return totalCalories, totalCarbs, totalProtein, totalFat, ingredientsNotFound


def findNutritionByName(nutritionList, ingredient):
    if not ingredient:
        return None

    ingredient = ingredient.strip().lower()

    for nutrition in nutritionList:
        name = str(nutrition.get("Ingredient Name", "").strip().lower())

        if name == ingredient:
            return nutrition
        if ingredient in name or name in ingredient:
            return nutrition
    return None

