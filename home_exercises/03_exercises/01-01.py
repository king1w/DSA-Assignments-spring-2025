def generate_multiplication_table(n):
    table = []
    for i in range(1, n + 1):
        row = []
        for j in range(1, n + 1):
            row.append(i * j)
        table.append(row)

    for row in table:
        formatted_row = " ".join(f"{value:3}" for value in row)
        print(formatted_row)
n = 10 
generate_multiplication_table(n)

    