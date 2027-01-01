#age = [3,7,5,9,1]
#for i in range(len(age)-1):
#    for j in range(len(age)-i-1):
#        if age[j] > age[j+1]: # lowest value sort if to sort highest value change the compareing operater " <"
#           age[j], age[j+1] = age[j+1], age[j]
#
#print(age)

# Improve version

age = [3,7,5,9,1]
for i in range(len(age)-1):
    swaped = False
    for j in range(len(age)-i-1):
        if age[j] > age[j+1]: # lowest value sort if to sort highest value change the compareing operater " <"
           age[j], age[j+1] = age[j+1], age[j]
           swaped = True

    if  not swaped:
        break

print(age)