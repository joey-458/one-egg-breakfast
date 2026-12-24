line = "Fry the egg in brown butter until the edges lace, spoon over chili crisp and flaky salt, then slide it onto garlicky yogurt toast: crispy, runny, restaurant-level in four minutes."
assert len(line) <= 180, len(line)
with open("/output/entry.txt", "w") as f:
    f.write(line)
