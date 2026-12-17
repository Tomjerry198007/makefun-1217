# Iced matcha latte recipe in grams.
import os

recipe = """Iced Matcha Latte (350g glass)
Ingredients: ceremonial matcha 4g, water 60g at 75C, milk 180g, honey or syrup 12g, ice 120g.
1. Sift matcha into a bowl, add water, whisk in a fast W motion 20 seconds until glossy with fine foam.
2. Stir sweetener into the warm matcha until dissolved.
3. Fill the glass with ice, pour in milk, then pour matcha slowly over the back of a spoon for a green layer.
Tip: water hotter than 80C makes matcha bitter; 75C keeps it sweet. Ratio 4g matcha to 180g milk tastes rich, not milky."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as out:
    out.write(recipe)
