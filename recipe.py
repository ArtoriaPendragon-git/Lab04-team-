def my_favourite_recipe():
    """my recipe"""
    recipe={
         "name":"StrawberryMilkshake"
         "ingredients":["fresh stawberry","milk","ice","bee","banana"]
         "steps":[
"Wash and hull the strawberries,peel and slice the banana",
"Put all ingredients into a blender",
"Blend at high speed for 30 secongs until smooth",
"Pour into a glass and decorate with strawberry slices",
"Chill before serving for better taste",
    ]
}
    return recipe
 
if name == "main":
food = junhuading_StrawberryMilkshake_recipe()
  print("Recipe Name:",food["name"])
 print("Ingreidents:",food["ingreidents"])
 print("Cooking Steps:")
 for i , step in enumerate(food["steps"],1):
   print(f"{i}.{step}")

