"""
# Author: Kyle Andrade
# Date: 03/10/2026
# Description:
    This program handles the opening, creation, saving, and closing of the files

    The user will be prompted if they would like to use their own files (with the same format),
            or if they would like the files to be created for them (if they are starting a new file)
    If the user wants their files to be created for them, then the recipe and nutrition files
            will be created in the same directory
    If the user wants to upload their own recipe and nutrition file,
            the user will be prompted to upload both files.
        If a file is missing or has ('N/A') as input, then a new file will be created
                in the same directory.
        After the files exits, the user will be able to read, write, and edit data on both files.


    Functions in the program:
    * prompt_CSV
    * open_CSV
    * save_CSV
    * close_CSV
"""
import csv
# IMPORTS #
from pathlib import Path

DEFAULT_DIRECTORY = Path(__file__).parent
DEFAULT_RECIPE_FILE_NAME = "recipe.csv"
DEFAULT_NUTRITION_FILE_NAME = "nutrition.csv"

# Headers #
RECIPE_HEADER = [
    "Recipe Name",
    "Recipe Category",
    "Recipe Ingredients",
    "Recipe Servings",
    "Favorite Recipe",
    "Total Calories",
    "Total Carbs",
    "Total Protein",
    "Total Fat",
] # End recipe header

NUTRITION_HEADER = [
    "Ingredient Name",
    "Total Calories",
    "Total Carbs",
    "Total Protein",
    "Total Fat",
] # End nutrition header

# TODO Initialize CSV File
def initialize_CSV(recipeFile = DEFAULT_RECIPE_FILE_NAME, nutritionFile = DEFAULT_NUTRITION_FILE_NAME):
    """
    Creates the CSV file with the correct headers.
    """
    for fileName, header in ([recipeFile, RECIPE_HEADER], [nutritionFile, NUTRITION_HEADER]):
        path = DEFAULT_DIRECTORY / fileName
        if not path.exists():
            with open(path, "w+", newline = "") as file:
                writer = csv.DictWriter(file, fieldnames=header)
                writer.writeheader()


def prompt_CSV():
    """
    Asks user if they want to enter their own files or if they would like theirs created for them.
        If the user wants theirs created for them, then it will return the default names for
                both recipe and nutrition files.
        If the user wants to upload their own recipe and nutrition file,
                the user will be prompted for both files and will return those paths.
            If ('N/A') is the input for a file name, it will return the default for that file.
    """
    option = ""
    recipeFile = ""
    nutritionFile = ""

    while option.lower() not in ["y", "n"]:
        option = input("Would you like to load a CSV files? (y/n): ")

    # User does not want to load their files
    if option.lower() == 'n':
        return DEFAULT_RECIPE_FILE_NAME, DEFAULT_NUTRITION_FILE_NAME

    recipeFile = input("Please enter the name of the recipe file or enter (N/A): ")
    nutritionFile = input("Please enter the name of the nutrition file or enter (N/A): ")

    if recipeFile.upper() == "N/A":
        recipeFile = DEFAULT_RECIPE_FILE_NAME
    if nutritionFile.upper() == "N/A":
        nutritionFile = DEFAULT_NUTRITION_FILE_NAME

    return recipeFile, nutritionFile

# TODO Open File
def open_CSV(recipeFile, nutritionFile):
    """
    Gets the recipeFile and the nutritionFile to open.
    Checks if the path exists for both the recipe file and the nutrition file,
        If no path exists for either one, it will create the file under the name that was passed in.

    Opens both files and returns the data to dictionaries

    :param recipeFile:
    :param nutritionFile:
    :return:
    """
    initialize_CSV(recipeFile, nutritionFile)

    recipePath = DEFAULT_DIRECTORY / recipeFile
    nutritionPath = DEFAULT_DIRECTORY / nutritionFile

    with open(recipePath, "r") as f:
        reader = csv.DictReader(f)
        recipes = list(reader)

    with open(nutritionPath, "r") as f:
        reader = csv.DictReader(f)
        nutrition = list(reader)

    print(f"Loaded {len(recipes)} recipes from {recipeFile} and {len(nutrition)} nutrition's from {nutritionFile}")

    return recipes, nutrition



# TODO Save File
def save_CSV(recipeFile, nutritionFile, recipes, nutrition):
    recipePath = DEFAULT_DIRECTORY / recipeFile
    nutritionPath = DEFAULT_DIRECTORY / nutritionFile
    with open(recipePath, "w", newline='') as f:
        writer = csv.DictWriter(f, fieldnames = RECIPE_HEADER)
        writer.writeheader()
        writer.writerows(recipes)
    print(f"Saved {len(recipes)} recipes to {recipeFile}")

    with open(nutritionPath, "w", newline='') as f:
        writer = csv.DictWriter(f, fieldnames = NUTRITION_HEADER)
        writer.writeheader()
        writer.writerows(nutrition)
    print(f"Saved {len(nutrition)} nutrition to {nutritionFile}")


# TODO Close File
def close_CSV(recipeFile, nutritionFile, recipes, nutrition):
    save_CSV(recipeFile, nutritionFile, recipes, nutrition)
    print(f"Closed {recipeFile} and {nutritionFile}")
