# function to calculate raw materials
def calculate_raw_materials(item, quantity, recipes):
    if item not in recipes:
        return {item: quantity}

    raw_mat = {}
    for comp, amount in recipes[item].items():
        sub_mat = calculate_raw_materials(comp, amount * quantity, recipes)
        for mat, mat_q in sub_mat.items():
            raw_mat[mat] = raw_mat.get(mat, 0) + mat_q

    return raw_mat

if __name__ == "__main__":
    recipes = {
        'SteelSword': {'SteelIngot': 2, 'LeatherGrip': 1},
        'SteelIngot': {'IronOre': 3, 'Coal': 2},
        'LeatherGrip': {'Leather': 1, 'String': 2},
        'String': {'PlantFibers': 3}
    }
    print(calculate_raw_materials('SteelSword', 5, recipes))
