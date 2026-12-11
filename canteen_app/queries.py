from db_config import get_connection


def get_categories():
    with get_connection() as conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, name FROM categories ORDER BY name")
        result = cursor.fetchall()
        cursor.close()
        return result


def get_all_recipes():
    with get_connection() as conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT r.id, r.name, r.description, c.name AS category
            FROM recipes r
            JOIN categories c ON r.category_id = c.id
            ORDER BY c.name, r.name
            """
        )
        result = cursor.fetchall()
        cursor.close()
        return result


def get_recipes_by_category(category_id):
    with get_connection() as conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT r.id, r.name, r.description, c.name AS category
            FROM recipes r
            JOIN categories c ON r.category_id = c.id
            WHERE c.id = %s
            ORDER BY r.name
            """,
            (category_id,)
        )
        result = cursor.fetchall()
        cursor.close()
        return result


def search_recipes_by_ingredient(ingredient_name):
    with get_connection() as conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT DISTINCT r.id, r.name, r.description, c.name AS category
            FROM recipes r
            JOIN categories c ON r.category_id = c.id
            JOIN recipe_ingredients ri ON ri.recipe_id = r.id
            JOIN ingredients i ON i.id = ri.ingredient_id
            WHERE i.name LIKE %s
            ORDER BY r.name
            """,
            (f"%{ingredient_name}%",)
        )
        result = cursor.fetchall()
        cursor.close()
        return result


def get_recipe_details(recipe_id):
    with get_connection() as conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT id, name, description FROM recipes WHERE id = %s",
            (recipe_id,)
        )
        recipe = cursor.fetchone()
        if not recipe:
            cursor.close()
            return None

        cursor.execute(
            """
            SELECT i.name, ri.grams, i.calories_per_100g
            FROM recipe_ingredients ri
            JOIN ingredients i ON i.id = ri.ingredient_id
            WHERE ri.recipe_id = %s
            ORDER BY i.name
            """,
            (recipe_id,)
        )
        recipe["ingredients"] = cursor.fetchall()
        cursor.close()
        return recipe


def calculate_recipe_calories(recipe_id):
    recipe = get_recipe_details(recipe_id)
    if not recipe:
        return 0
    total = sum(
        ing["grams"] * ing["calories_per_100g"] / 100
        for ing in recipe["ingredients"]
    )
    return round(total, 1)