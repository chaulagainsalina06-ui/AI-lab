# Tower of Hanoi Problem

# Step 1: Define the function
def tower_of_hanoi(n, source, auxiliary, destination):

    # Step 2: Base condition
    if n == 1:
        print("Move disk 1 from", source, "to", destination)
        return

    # Step 3: Move n-1 disks from source to auxiliary
    tower_of_hanoi(n - 1, source, destination, auxiliary)

    # Step 4: Move the largest disk to destination
    print("Move disk", n, "from", source, "to", destination)

    # Step 5: Move n-1 disks from auxiliary to destination
    tower_of_hanoi(n - 1, auxiliary, source, destination)


# Main program
n = 3

print("TOWER OF HANOI PROBLEM")
print("=" * 55)

print("Number of disks:", n)

print("\nInitial State:")
print("A: [3, 2, 1]    B: []    C: []")

print("\nSteps to solve:")
print("-" * 55)

tower_of_hanoi(n, 'A', 'B', 'C')

# Calculate total moves
total_moves = 2**n - 1

print("-" * 55)
print("Total number of moves:", total_moves)

print("\nFinal State:")
print("A: []    B: []    C: [3, 2, 1]")

print("Goal reached successfully!")
