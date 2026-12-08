
import json
import os
from http.server import HTTPServer, SimpleHTTPRequestHandler

# Read recipes from JSON
def load_recipes():
    with open("data/recipes.json", "r", encoding="utf-8") as file:
        return json.load(file)

# Read categories from JSON
def load_categories():
    with open("data/categories.json", "r", encoding="utf-8") as file:
        return json.load(file)

# Generate the website
def generate_website():
    recipes = load_recipes()
    categories = load_categories()

    html = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Recipe Manager</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: #f5f5f5;
                margin: 0;
                padding: 30px;
            }
            header {
                text-align: center;
                background: #e67e22;
                color: white;
                padding: 25px;
                border-radius: 12px;
            }
            .categories {
                text-align: center;
                margin: 25px;
            }
            .categories span {
                background: white;
                padding: 10px 15px;
                margin: 5px;
                border-radius: 20px;
                display: inline-block;
            }
            .recipes {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
                gap: 20px;
            }
            .recipe {
                background: white;
                padding: 20px;
                border-radius: 12px;
                box-shadow: 0 2px 8px #ddd;
            }
            .recipe h2 {
                color: #d35400;
            }
            .time {
                color: #666;
                font-weight: bold;
            }
        </style>
    </head>
    <body>
        <header>
            <h1>Recipe Manager</h1>
            <p>Discover and explore delicious recipes!</p>
        </header>

        <div class="categories">
            <h2>Categories</h2>
    """

    for category in categories:
        html += f"<span>{category}</span>"

    html += """
        </div>
        <h2>Our Recipes</h2>
        <div class="recipes">
    """

    for recipe in recipes:
        ingredients = ", ".join(recipe["ingredients"])

        html += f"""
            <div class="recipe">
                <h2>{recipe["name"]}</h2>
                <p>{recipe["description"]}</p>
                <p><strong>Category:</strong> {recipe["category"]}</p>
                <p class="time">Preparation: {recipe["time"]} minutes</p>
                <p><strong>Ingredients:</strong> {ingredients}</p>
            </div>
        """

    html += """
        </div>
    </body>
    </html>
    """

    os.makedirs("public", exist_ok=True)

    with open("public/index.html", "w", encoding="utf-8") as file:
        file.write(html)

    print("Website generated successfully!")
    print(f"Number of recipes: {len(recipes)}")

if __name__ == "__main__":
    import sys

    generate_website()

    if "--build" not in sys.argv:
        print("Starting local web server at http://localhost:8000")
        os.chdir("public")
        server = HTTPServer(("localhost", 8000), SimpleHTTPRequestHandler)
        server.serve_forever()