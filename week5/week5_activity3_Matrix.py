class Matrix:
    def __init__(self, data):
        self.data = data

    def multiply(self, other):
        result = []

        for i in range(len(self.data)):
            row = []

            for j in range(len(other.data[0])):
                total = 0

                for k in range(len(other.data)):
                    total += self.data[i][k] * other.data[k][j]

                row.append(total)

            result.append(row)

        return result


# Matrix 1
M1 = Matrix([
    [1, 2, 3],
    [4, 5, 6]
])

# Matrix 2
M2 = Matrix([
    [10, 11],
    [20, 21],
    [30, 31]
])

# Multiply matrices
result = M1.multiply(M2)

# Display result
print("Result of M1 × M2:")

for row in result:
    print(row)