# count = 0
# while count >= 10:
#     print(count)
#     count =+ 1
#
# else:
#     print("Count is not less equal 10")



items = [4, 8, 9, 7, 1]

term = int(input("Enter Search Term: "))

for i in range(len(items)):     #i - index
    if items[i] == term:        # converts index to actual items in the list
        print(term, "found at",  i)
        # print(f"{term} found at {i}")
        break   #to stop the code from continued iteration
    print(i)

# else:
#     print("Not found")






