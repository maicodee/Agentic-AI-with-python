flavours = ["lemon" , "Out_of_stock" , "Apple" , "Discontinued"]

for flavour in flavours:
    if flavour == "Out_of_stock":
        continue
    if flavour == "Discontinued":
        break
    print(f"{flavour} Your chai flavour")
