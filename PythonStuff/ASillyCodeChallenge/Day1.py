# Ye, so I should get the 3 most common Numbers and then multiply them.
# My idea is to make some sort a list, take input and if the input is already in that list, it will add one to some other number next to it. If not, it adds a new item to that list. I don't know which kind of list to use.
# Eh, I will go with a dictionary.
# Okay, I changed my mind. IDK how I would access the numbers at the end. I will go with a list, but use every second item as a counter.
# Okay, I changed my mind again. I will use two lists.
# Now I found out that the number of uses will not be the same on all three most used numbers.
# Oki, it works now.
# It was kind of fun.
# Okay, I found out, that it has multiple parts.

number = 0
silly_list = []
silly_counter = []

# Getting the lists:
while number != -1:    # This ends once I input -1, which will never be an ID.
    number = int(input())
    if number in silly_list:
        silly_counter[silly_list.index(number)] += 1 # I am adding 1 to the counter.
    else:
        silly_list.append(number)
        silly_counter.append(1)

# Getting the most used numbers and multiplying them:
biggest_number_of_appearals = 0
numbers_found = []
for i in range(len(silly_counter) - 1):
    if silly_counter[i] > biggest_number_of_appearals:
        biggest_number_of_appearals = silly_counter[i]
the_three_multiplied = 1
while len(numbers_found) < 3:
    for i in range(len(silly_counter) - 1):
        if silly_counter[i] == biggest_number_of_appearals and silly_list[i] not in numbers_found:
            the_three_multiplied = the_three_multiplied * int(silly_list[i])
            print("One of the three: ", silly_list[i], "    Appeared ", silly_counter[i], "times.")
            numbers_found.append(silly_list[i])
    biggest_number_of_appearals -= 1
print("Answer: ", the_three_multiplied)



# Part two:
# I will use the lists I already have, but tweak the searching part a little.

#"""
lowest_number_of_appearals = 1000    # Which is a lot.
more_numbers_found = []
for i in range(len(silly_counter) - 1):
    if silly_counter[i] < lowest_number_of_appearals:
        lowest_number_of_appearals = silly_counter[i]
the_three_multiplied = 1
while len(more_numbers_found) < 3:
    for i in range(len(silly_counter) - 1):
        if silly_counter[i] == lowest_number_of_appearals and silly_list[i] not in more_numbers_found:
            the_three_multiplied = the_three_multiplied * int(silly_list[i])
            print("One of the three: ", silly_list[i], "    Appeared ", silly_counter[i], "times.")
            more_numbers_found.append(silly_list[i])
    lowest_number_of_appearals += 1
print("Answer: ", the_three_multiplied)
#"""