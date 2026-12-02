with open("snacks.txt","w") as f:
    f.write("Lina,chips,2\n")
    f.write("Ali,juice,1\n")
    f.write("Hiba,chips,ok\n")
    f.write("Tarek,juice,3\n")
    f.write("Zeina,water,1\n")
    f.write("Sami,chips,4\n")
valid=[]
Sold={}
Kinds={}  
try:   
 with open("snacks.txt") as f:
    for lines in f:
        fields=lines.rstrip().split(",")
        names=fields[0]
        snack=fields[1]
        try:
            price=int(fields[2])
        except ValueError:
            continue
        valid.append([names,snack,price])
        if names not in Sold:
          Sold[names]=price
        else:
            Sold[names]+=price
        if snack not in Kinds:
            Kinds[snack]=[]
        Kinds[snack].append(names)
    print(len(valid))
    print(f"Sold: {Sold}")
    print(f"Kinds: {Kinds}")
    print(len(Kinds["chips"]))
    
    with open("big.txt","w") as f:
      for line in valid:
          if line[2]>=3:
           f.write(line[0]+"\n")

except FileNotFoundError:
    print("File not found.")