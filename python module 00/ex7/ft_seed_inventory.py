

def ft_seed_inventory(seed_type,quantity,unit) -> None:
    if unit.strip().lower() == "packets":
        print(seed_type + "seeds:",quantity,"packets available")
    else: 
        if unit.strip().lower() == "grams":
            print(seed_type +"seeds:",quantity ,"grams total")
        else:
            if unit.strip().lower() == "area":
                print(seed_type + "seeds: covers", quantity ," square meters")