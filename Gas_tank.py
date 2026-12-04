#obtaining how much gas their gas tank holds
def mile_per_gal(mpg):
    mpg= int(float(final_mile_avg / gallons))
    return mpg
print("Hello, im here to calculate your miler per gallon (MPG) or miles per liter (MPL)")
#asking what type of unit meausre thier gas tank uses
volume_used = str(input("Is your tank in liters or gallons?"))
#going through if they are using liters
while volume_used == str("liters"):
    liters_conf = input("would you like to convert to gallons?")
    if liters_conf == str("yes") or str("y") or str("Y"):
#obtaining how many liters their tank holds
        liters_gal = int(float(input("How many liters does your tank hold?")))
#made it so the value cannot be 0 or a negative number. If it is it redos the code until a positive number is inputted
        while liters_gal <= 0:
            print("redo")     
            liters_gal = int(float(input("How many liters does your tank hold?")))
        if liters_gal >= 0:
            gallons =  liters_gal * .264172 
            print(f"Your tank holds {gallons} gallons")
            print("Now we will calculate the average miles you drive. You will give 4 input values, one at a time")
           #adding a list and asks for 4 examples of users input, for how many miles they drive. then averaging it
            mile_avg = []
            mile_avg.append(int(float(input("First value:"))))
            mile_avg.append(int(float(input("Second value:"))))
            mile_avg.append(int(float(input("Third value:"))))
            mile_avg.append(int(float(input("Fourth value:")))) 
            final_mile_avg = sum(mile_avg) / len(mile_avg)
            #a calculation which adds up users inputs into a list and averages them out
            print(f"Your average mile is {final_mile_avg}")
            print("Now we will calculate your final MPG")
            mil_g = final_mile_avg / gallons
            print(f"Your MPG is {mil_g}")
            break 
        break
    #having trouble implementing this area in that does not do the conversion 
    while liters_conf == str("n") or str("no") or str("No"):
     liters_gal = int(float(input("How many liters does your tank hold?")))
     print("Now we will calculate the average miles you drive. You will give 4 input values, one at a time")
     mile_avg = []
     mile_avg.append(int(float(input("First value:"))))
     mile_avg.append(int(float(input("Second value:"))))
     mile_avg.append(int(float(input("Third value:"))))
     mile_avg.append(int(float(input("Fourth value:")))) 
     final_mile_avg = sum(mile_avg) / len(mile_avg)
     print(f"Your average mile is {final_mile_avg}")
     print("Now we will calculate your final MPL")
     mil_l = final_mile_avg / liters_gal
     print(f"Your MPL is {mil_l}")
#gives calculation of liters to gallons
     thanks = str("Thank you for participation")
     print(thanks)
     break
    break
if volume_used == str("gallons") or str("Gallons"):
    gal_conf = int(float(input("How many gallons does your tank hold?")))
    #making sure no negative value is given
    while gal_conf <= 0:
        print("redo")
        gal_conf = int(float(input("How many gallons does your tank hold?")))
    if gal_conf >= 0:
        print("Now we will calculate the average miles you drive. You will give 4 input values, one at a time")
       #finiding the 4 recent miles driven before tank ran out, then averaging
        mile_avg = []
        mile_avg.append(int(float(input("First value:"))))
        mile_avg.append(int(float(input("Second value:"))))
        mile_avg.append(int(float(input("Third value:"))))
        mile_avg.append(int(float(input("Fourth value:"))))
        final_mile_avg = sum(mile_avg) / len(mile_avg)
        print(f"Your average mile is {final_mile_avg}")
        print("Now we will calculate your final MPG")
        mil_g = final_mile_avg / gal_conf
        print(f"Your MPG is {mil_g}")
        thanks = str("Thank you for participation")
        print(thanks)