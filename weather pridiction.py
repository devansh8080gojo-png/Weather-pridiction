weather=(1,0,0,0,1,1,0)
sunny=0
rainy=0

for i in range (7):
    if(weather==0):
        sunny +=1
        windy+= 1
        
if (sunny>rainy):
    print("Good weather")
else:
    print("Bad weather")