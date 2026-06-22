def print_pattern_table(n):
    print("")
    print(f"MULTIPLICATION TABLES FROM 1 TO {n}")

    # Multiplication tables
    for i in range(1, n + 1):
        print("")
        print(f"Table of {i}")
        print("-" * 15)

        for j in range(1, n + 1):
            result = i * j

            # Highlight multiples of 3, 5, or 7
            if result % 3 == 0 or result % 5 == 0 or result % 7 == 0:
                print(f"{i} x {j} = {result} *")
            else:
                print(f"{i} x {j} = {result}")

    # Pattern section
    print("")
    print(f"PATTERN FOR n = {n}")

    # Triangle pattern
    for row in range(1, n + 1):
        for col in range(row):
            print("*", end=" ")
        print()


# Main code
print_pattern_table(10)

print("")
print("" + "=" * 50 + "")

print_pattern_table(15)