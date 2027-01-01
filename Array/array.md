**Arrays**
An arry is a data structure used to store multiple elements.
It is used by a lot of algorithms.
Arrays are indexed, means that each value in array has an index.It always start with index 0 in programming language like python, java and C.

- **Time Complexity**
- [Graph, Time Complexity graph](/Array/download.png)

**Lowest Value Of Array Sorting**

**Implementation**

1. Assign a variable 'minVal' and set it equal to the first value of the array.
2. Go through every element in array.
3. If the current element has lower value than "minVal" update the 'minVal' to this
   value.
4. Loop through all the elements in the array,
   - Pseudocode

- Variable 'minVal' = array[0]
- For each element in array
- If current element < minVal
- minVal = current element

```
 array = [2,5,8,1,9,3]
 minVal = array[0]
 for i in array:
     if i < minVal:
         minVal = i
 print(minVal)


```

- **Algorithm Time Complexity**

- [graph, Time complexity of **Lowest Value Of Array Sorting** ](/Array/img_runtime_findlowest.png)

In the above program, the time the algorithm requires to execute is porportional or linear,
to the volume of the data set because algorithm must visit every element one time to find the lowest value.
