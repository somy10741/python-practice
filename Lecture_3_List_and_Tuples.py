# WAP to ask the user to enter names of their 3 favourate movies and store them in a list
# movies=[]
# movies.append(input("Enter the first movie : "))
# movies.append(input("Enter the Second movie : "))
# movies.append(input("Enter the third movie : "))
# print(movies)


# WAP to check if a list contains a palindrome of elements.(Hint: use copy() method)
# val = [1,2,3,1]
# val_copy = val.copy()
# val_copy.reverse()

# if(val == val_copy):
#     print("It is palindrome")
# else:
#     print("It is not palindrome")

# WAP to count the number of students with the "A" grade in the following tuple ("C", "D", "A", "A", "B", "B", "A")
# Also store the above values in a list and sort them from "A" to  "D"

#part 1
val_Tuple = ("C", "D", "A", "A", "B", "B", "A")
print(val_Tuple.count("A"))

#part 2
val_List = ["C", "D", "A", "A", "B", "B", "A"]
val_List.sort()
print(val_List)
