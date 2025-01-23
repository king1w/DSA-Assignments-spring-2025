
def numbers(b):
    k = 0
    sequence = [1]
    response = []
    while k <= b:
        k = k + 1
        sequence.append(sequence[k - 1] + sequence[k - 1])
    for ind in range(b):
        response.append(sequence[ind])
    return response


# Test
input_01_01 = 13
# TODO: Set the correct input value

response_01_01 = numbers(input_01_01)
print(response_01_01)