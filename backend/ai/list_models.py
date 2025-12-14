import replicate

for model in replicate.models.list():
    if "instant" in model.name.lower():
        print(model.name)
