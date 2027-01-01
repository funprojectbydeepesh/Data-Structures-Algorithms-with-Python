**Bubble Sort Algorithm**
It is an algorithm that sorts an array from the lowest value to highest value.
"Bubble" comes from how this algorthim works, it makes the highest values "Bubble up"

**How it works**

1. Go through the array, one value at a time.
2. For each value, compare the value with the next value.
3. If the value is higher than the next one, swap the values so that the highest value comes last.
4. Go through the array as many times as there are values in the arry.

**To get idea**
We implement the Bubble algorithm manually.

- Step 1: We start an unsorted array.
  [3,7,5,9,1]
- Step 2: We look at the first value.Compare the value but first value is lowest to next that's why we don't swap the value.
  [3,7,5,9,1]
- Step 3: Now we move forward and compare the value 7 and 5,next value is lower
  [3,7,5,9,1]
- Step 4: So we swap the value
  [3,5,7,9,1]
- Step 5: Taking one step forward, looking at 7 and 9 , we don't swap again.
  [3,5,7,9,1]
- Step 6: We compare the next value and swap the value
  [3,5,7,1,9]

- We loop for several time and achieve the letter.

**Bubble Sort Implementation**

1. An array with value to sort
2. An inner loop that goes through the array and swapa values if the inital value is higher the next value. This loop must loop through one less value each time runs
3. An outer loop that controls how many times the inner loop must run. For an array with n values, this outer loop must run n-1 times.

```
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


```

**Time Complexity**
The bubble sort algorithm loops two times n.n comparison done in toal iteration, in sum up the time complexity for this sort is : O(n\*2)

![bubbletc, the bubble sort](/Array/bubble%20sort/bubbletc.png)
