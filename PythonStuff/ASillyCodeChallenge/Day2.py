# Yay, another day, another challenge!
# I know how to solve this one in a complicated way, but it would take a long time to code.
# Okay, no. I found a simple way to do it that does not contain an if for every combination.

# Sequence: roygbvroygbvroygbv...

sequence = "roygbvroygbv"
position = "r"    # Starting position
instructions = str(input())
traveled = 0
for i in range(len(instructions)):
    for j in range(int(len(sequence) / 2)):
        if sequence[sequence.index(position) + j + 1] == instructions[i]:
            traveled = traveled + j + 1
            print("Current postition: ", position)
            print("Instruction: ", instructions[i])
            print("Moved by: ", j +1)
            position = instructions[i]
            print("New position: ", position)
            print("Traveled so far: ", traveled, "\n")
            break
print("Traveled: ", traveled)



# Part two

for i in range(int(len(sequence) / 2)):
    print("There is ", instructions.count(sequence[i]), " of ", sequence[i])

arranged = ""
i = int(len(sequence) / 2)
while i > 0:    # Okay, this is silly, but it works.
    for j in range(instructions.count(sequence[i])):
            arranged += sequence[i]
    i -= 1
print("New instructions:\n", arranged)

# You need to run the program again with the new instructions.