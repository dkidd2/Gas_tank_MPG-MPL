#obtaining how much gas their gas tank holds
print("Hello, im here to calculate your miler per gallon (MPG) or miles per liter (MPL)")
#asking what type of unit meausre thier gas tank uses
volume_used = str(input("Is your tank in liters or gallons?"))
#going through if they are using liters
while volume_used == str("liters"):
    liters_conf = input("would you like to convert to gallons?")
    while liters_conf == str("yes") or str("y") or str("Y"):
#obtaining how many liters their tank holds
        liters_gal = int(float(input("How many liters does your tank hold?")))
#made it so the value cannot be 0 or a negative number. If it is it redos the code until a positive number is inputted
        while liters_gal <= 0:
            print("redo")     
            liters_gal = int(float(input("How many liters does your tank hold?")))
        if liters_gal >= 0:
            gallons =  liters_gal * .264172 
            print(f"Your tank holds {gallons} gallons")
            print("Now we will calculate the averagve miles you drive. You will give 4 input values, one at a time")
            mile_avg = []
            mile_avg.append(int(input("First value:")))
            mile_avg.append(int(input("Secons value:")))
            mile_avg.append(int(input("Third value:")))
            mile_avg.append(int(input("Fourth value:")))
    if liters_conf == str("no") or str("n") or str("N"):


#gives calculation of liters to gallons
        gal = f"You have {liters} gallons in your gas tank"
    print(gal)
if volume_used == str("gallons") or str("Gallons"):
    gal_conf = int(float(input("How many gallons does your tank hold?")))
    while gal_conf <= 0:
        print("redo")
        gal_conf = int(float(input("How many gallons does your tank hold?")))
    if gal_conf >= 0:
        print("Now we will calculate the averagve miles you drive. You will give 4 input values, one at a time")
        mile_avg = []
        mile_avg.append(int(input("First value:")))
        mile_avg.append(int(input("Secons value:")))
        mile_avg.append(int(input("Third value:")))
        mile_avg.append(int(input("Fourth value:")))
        final_mile_avg = sum(mile_avg) / len(mile_avg)
        print(f"Your average mile is {final_mile_avg}")