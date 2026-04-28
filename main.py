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

# !!!!! TODO Categories should be a selection from list, not a free-input form !!!!! #
# TODO CSV File for the Nutrition Facts of each ingredient

# IMPORTS #
import recipeHandler
import fileHandler
import inputHandler

recipeFile, nutritionFile = fileHandler.prompt_CSV()
recipes, nutrition = fileHandler.open_CSV(recipeFile, nutritionFile)

mainChoice = 0
choice = 0
while mainChoice != 7:
    # Gets Choice
    mainChoice = inputHandler.getMainMenuChoice()
    print(mainChoice)
    # Sets back to 0 before getting the user choice
    choice = 0

    # Methods for choice:

    # 1) Recipe Management
    if mainChoice == 1:
        while choice != 5:
            choice = inputHandler.recipeManagementChoice()
            # 1.1) View All Recipes
            if choice == 1:
                inputHandler.viewAllRecipes(recipes)
            # 1.2) Add Recipe
            if choice == 2:
                inputHandler.addRecipe(recipes, nutrition)
                fileHandler.save_CSV(recipeFile, nutritionFile, recipes, nutrition)
            # 1.3) Edit Recipe
            elif choice == 3:
                inputHandler.editRecipe(recipes, nutrition)
                fileHandler.save_CSV(recipeFile, nutritionFile, recipes, nutrition)
            # 1.4) Delete Recipe
            elif choice == 4:
                inputHandler.deleteRecipe(recipes)
                fileHandler.save_CSV(recipeFile, nutritionFile, recipes, nutrition)
            # 1.5) Return to Main Menu
            elif choice == 5:
                inputHandler.returnToMainMenu()
                break

    # 2) Nutrition Management
    elif mainChoice == 2:
        while choice != 5:
            choice = inputHandler.nutritionManagementChoice()

            # 2.1) View All Nutrition Data
            if choice == 1:
                inputHandler.viewAllNutritionData(nutrition)

            # 2.2) Add New Nutrition Data
            if choice == 2:
                inputHandler.addNutritionData(nutrition)
                fileHandler.save_CSV(recipeFile, nutritionFile, recipes, nutrition)

            # 2.3) Edit Nutrition Data
            elif choice == 3:
                inputHandler.editNutritionData(nutrition)
                fileHandler.save_CSV(recipeFile, nutritionFile, recipes, nutrition)

            # 2.4) Delete Nutrition Data
            elif choice == 4:
                inputHandler.deleteNutritionData(nutrition)
                fileHandler.save_CSV(recipeFile, nutritionFile, recipes, nutrition)

            # 2.5) Return to Main Menu
            elif choice == 5:
                inputHandler.returnToMainMenu()

    # TODO 3) Search and Sort
    elif mainChoice == 3:
        while choice != 9:
            choice = inputHandler.searchSortMenu()

            # 3.1) View All Recipe
            if choice == 1:
                inputHandler.viewAllRecipes(recipes)

            # 3.2) View All Nutrition Data
            elif choice == 2:
                inputHandler.viewAllNutritionData(nutrition)

            # 3.3) Search Recipe by Name
            elif choice == 3:
                inputHandler.searchRecipeByName(recipes)

            # 3.4) Search Nutrition by Name
            elif choice == 4:
                inputHandler.searchNutritionDataName(nutrition)

            # 3.5) Search Recipes by Ingredients
            elif choice == 5:
                inputHandler.searchRecipeByIngredients(recipes)

            # 3.6) View Recipes by Name Alphabetically
            elif choice == 6:
                inputHandler.viewRecipesAlphabetically(recipes)

            # 3.7) Search Recipes by Category
            elif choice == 7:
                inputHandler.searchRecipesCategory(recipes)

            elif choice == 8:
                inputHandler.viewRecipesCategory(recipes)

            # 3.9) Go Back to Main Menu
            elif choice == 9:
                inputHandler.returnToMainMenu()
                break

    # TODO 4) Meal Planning and Tools
    elif mainChoice == 4:
        while choice != 2:
            choice = inputHandler.mealPlanningToolsMenu()

            # TODO 4.1) View Recipes by Category
            if choice == 1:
                inputHandler.viewRecipesCategory(recipes)

            # TODO 4.2) Scale Recipe
            #elif choice == 2:
                #inputHandler.scaleRecipe(recipes)

            # TODO 4.3) Generate Shopping List
            #elif choice == 3:
                #inputHandler.generateShoppingList(recipes)

            # 4.4) Go Back to Main Menu
            elif choice == 2:
                inputHandler.returnToMainMenu()
                break

    # 5) Favorites
    elif mainChoice == 5:
        while choice != 4:
            choice = inputHandler.favoritesMenu()

            # 5.1) View Favorites
            if choice == 1:
                inputHandler.viewFavorites(recipes)

            # 5.2) Add Favorites
            elif choice == 2:
                inputHandler.addFavorites(recipes)

            # 5.3) Remove Favorites
            elif choice == 3:
                inputHandler.removeFavorites(recipes)

            # 5.4) Go Back to Main Menu
            elif choice == 4:
                inputHandler.returnToMainMenu()

    # 6) Save File
    elif mainChoice == 6:
        fileHandler.save_CSV(recipeFile, nutritionFile, recipes, nutrition)

    # 7) Exit Program
    elif mainChoice == 7:
        fileHandler.close_CSV(recipeFile, nutritionFile, recipes, nutrition)


print(f"Program Finished.  {recipeFile} and {nutritionFile} saved.")