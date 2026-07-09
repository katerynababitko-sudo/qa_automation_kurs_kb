test_input_list = ["1, 2, 3, 4", "1, 2, 3, 4, 50", "qwerty1, 2, 3"]


def array_element_sum(input_list):
    result = []

    for k in input_list:
        try:
            total_sum = sum(map(int, k.split(",")))
            result.append(total_sum)
        except ValueError:
            result.append("Incorrect data type -> couldn't calculate the sum")
    return result


print(array_element_sum(test_input_list))
