# WAP to ask the user to enter names of their 3 favourate movies and store them in a list
# movies=[]
# movies.append(input("Enter the first movie : "))
# movies.append(input("Enter the Second movie : "))
# movies.append(input("Enter the third movie : "))
# print(movies)


# WAP to check if a list contains a palindrome of elements.(Hint: use copy() method)
val = [1,2,3,1]
val_copy = val.copy()
val_copy.reverse()

if(val == val_copy):
    print("It is palindrome")
else:
    print("It is not palindrome")