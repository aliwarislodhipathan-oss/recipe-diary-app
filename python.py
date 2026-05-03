import streamlit as st
import json
import os

FILE_NAME = "recipes.json"

# Load recipes
def load_recipes():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save recipes
def save_recipes(recipes):
    with open(FILE_NAME, "w") as file:
        json.dump(recipes, file, indent=4)

# Page title
st.set_page_config(page_title="Recipe Diary", page_icon="📖")
st.title("📖 Recipe Diary App")

menu = ["Add Recipe", "View Recipes", "Search Recipe"]
choice = st.sidebar.selectbox("Menu", menu)

recipes = load_recipes()

# ➕ Add Recipe
if choice == "Add Recipe":
    st.subheader("Add New Recipe")

    name = st.text_input("Recipe Name")
    ingredients = st.text_area("Ingredients (comma separated)")
    instructions = st.text_area("Instructions")

    if st.button("Save Recipe"):
        if name and ingredients and instructions:
            recipe = {
                "name": name,
                "ingredients": ingredients.split(","),
                "instructions": instructions
            }

            recipes.append(recipe)
            save_recipes(recipes)
            st.success("✅ Recipe saved successfully!")
        else:
            st.warning("⚠️ Please fill all fields")

# 📋 View Recipes
elif choice == "View Recipes":
    st.subheader("All Recipes")

    if not recipes:
        st.info("No recipes found")
    else:
        for i, recipe in enumerate(recipes, 1):
            with st.expander(f"{i}. {recipe['name']}"):
                st.write("**Ingredients:**")
                st.write(", ".join(recipe["ingredients"]))
                st.write("**Instructions:**")
                st.write(recipe["instructions"])

# 🔍 Search Recipe
elif choice == "Search Recipe":
    st.subheader("Search Recipe")

    keyword = st.text_input("Enter recipe name")

    if keyword:
        found = False
        for recipe in recipes:
            if keyword.lower() in recipe["name"].lower():
                st.success(f"Found: {recipe['name']}")
                st.write("**Ingredients:**", ", ".join(recipe["ingredients"]))
                st.write("**Instructions:**", recipe["instructions"])
                st.markdown("---")
                found = True

        if not found:
            st.error("❌ Recipe not found")