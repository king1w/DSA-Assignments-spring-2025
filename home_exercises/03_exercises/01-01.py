def generate_multiplication_table(n):
    table = []
    for i in range(1, n + 1):
        rivi = []
        for j in range(1, n + 1):
            rivi.append(i * j)
        table.append(rivi)


n = 10 
generate_multiplication_table(n)

    