import sys

if len(sys.argv) != 2:
    print("Usage: python program.py <temp>")
    sys.exit(1)

temp = int(sys.argv[1])

if(temp < 15):
    print("Cold")
elif(temp < 30 and temp > 15):
    print("Normal")
elif(temp > 30):
    print("Hot")
else:
    print("Error")
    
