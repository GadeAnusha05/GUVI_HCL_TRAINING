unit=int(input("enter the number of units:"))
if unit in range(0,100):
    print("cost:",0)

elif unit in range(100,200):
    print("cost:",unit*3)

elif unit in range(200,400):
    print("cost:",unit*5)

elif unit in range(400,700):
    print("cost:",unit*7)

elif unit>700:
    print("commercial")