# shallow copy and deep copy

import copy

original_list = [[1,2,3],[4,5,6]]

ShallowCopiedList = copy.copy(original_list)
DeepCopiedList = copy.deepcopy(original_list)

print("Original List:", original_list)

#  original list modifying 
original_list[0][0] = {'a': 1,'b': 2}


print("Original List after modification:", original_list)
print("Shallow Copied List:", ShallowCopiedList)
print("Deep Copied List:", DeepCopiedList)



"""
Shallow Copy

Definition: Creates a new object, but does not recursively copy the objects it contains.

Instead, it copies references to the child objects.

So, if the inner objects are mutable (like lists, dicts), changes to them affect both copies.

Deep Copy

Definition: Creates a new object and recursively copies all child objects.

The new object is fully independent of the original.


Analogy

Shallow Copy = "Cloning a house but using the same furniture inside." 

Deep Copy = "Cloning a house and also making brand new furniture." 


Shallow Copy

It only created a new outer list, but the inner lists ([1,2,3], [4,5,6]) are still shared between original_list and ShallowCopiedList.

So when you modified original_list[0][0], the change reflected in the shallow copy as well.


Deep Copy

It recursively cloned all inner objects.

So the DeepCopiedList remains completely independent of the changes in the original.


 Key Takeaway

Shallow Copy shares nested objects → changes in inner objects reflect.

Deep Copy makes a full independent clone → no reflection of changes.


"""