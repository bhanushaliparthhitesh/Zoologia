from encyclopedia.documents import Animal
with open('animal_list.txt', 'w') as f:
    for animal in Animal.objects:
        f.write(f"{animal.common_name}\n")
print("Done.")
