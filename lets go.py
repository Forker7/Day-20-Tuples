weather = (0,0,1,0,1,0,1)
sunny = 0
rainny = 0

for i in range(0,6+1):
    if (weather[i] == 0):
        rainny += 1

    else:
        sunny += 1
    
if (sunny>rainny):
    print("Good Weather Alert!")

else:
    print("Bad weather Alert!")