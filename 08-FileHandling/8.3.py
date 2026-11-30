total_words = 0

with open("pets.txt", "r", encoding="utf-8") as file:
    for line in file:
        
        print(line, end="")
        
        
        words = line.split()
        
        
        total_words += len(words)

print(f"\n\nLiczba słów w tekście: {total_words}")
