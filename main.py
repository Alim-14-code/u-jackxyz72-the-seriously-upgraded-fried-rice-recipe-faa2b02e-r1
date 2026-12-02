"""Smoky miso-brown butter fried rice: writes the full recipe to /output/entry.txt."""
import os

ENTRY = """SMOKY MISO-BROWN BUTTER FRIED RICE — serves 2

Sauce, whisked smooth: 2 tbsp white miso, 1 tbsp soy sauce, 1 tbsp mirin, 1 tsp sesame oil, 1/2 tsp sugar, 1 tsp vinegar.

You need: 3 cups day-old jasmine rice, 2 tbsp butter, 2 eggs, 1 cup corn, 1 cup peas, 3 garlic cloves (sliced), 3 spring onions, 1 tsp chilli flakes, 1/2 cup edamame.

1. Melt butter on medium-high till nutty (2 min). Fry garlic golden; scoop out.
2. Scramble eggs 30 sec into ribbons.
3. High heat: sear corn and peas 2 min undisturbed till it chars.
4. Add rice, press flat, leave 2 min to crisp, then toss. Pour sauce round the edges; toss 2 min till it glistens.
5. Fold in eggs, edamame, spring onions, chilli. Top with the garlic.

Variations: pineapple + cashews instead of corn; chorizo oil + smoked paprika instead of butter.

Tips: (1) Rice must be cold and day-old; steam then chill 1 hour if fresh. (2) Never crowd the wok; cook in two batches. (3) High heat, leave the rice still — stirring steams it soggy."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
