
import requests

URL = "https://www.themealdb.com/api/json/v1/1/random.php"


# Fetch a random recipe
def get_recipe():
    response = requests.get(URL, timeout=15)

    if response.status_code != 200:
        raise ValueError(f"API error: {response.status_code}")

    body = response.json()
    return body["meals"][0]


# Display recipe information
def display_recipe(recipe):
    print("\n--- Random Recipe ---")
    print(f"Meal: {recipe['strMeal']}")
    print(f"Category: {recipe['strCategory']}")
    print(f"Cuisine: {recipe['strArea']}")

    print("\nIngredients:")

    for i in range(1, 21):
        ingredient = recipe[f"strIngredient{i}"]
        measure = recipe[f"strMeasure{i}"]

        if ingredient and ingredient.strip():
            print(f"- {measure or ''} {ingredient}")

    print("\nInstructions:")
    print(recipe["strInstructions"])

    if recipe.get("strYoutube"):
        print(f"\nVideo: {recipe['strYoutube']}")


# Main program
def main():
    while True:
        try:
            recipe = get_recipe()
            display_recipe(recipe)

        except (requests.RequestException, ValueError) as error:
            print(f"Something went wrong: {error}")
            return

        choice = input(
            "\nWould you like another recipe? (Y/N): "
        ).strip().upper()

        if choice != "Y":
            print("Thanks for using the recipe generator!")
            break


if __name__ == "__main__":
    main()
