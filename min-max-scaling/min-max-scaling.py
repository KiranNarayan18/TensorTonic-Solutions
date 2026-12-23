def min_max_scaling(data: list) -> list:
    """
    Returns each data column scaled to the range from 0 through 1.
    """
    # Write code here
    output = data.copy()
    col_data = [list(i) for i in zip(*data)]

    for i in range(len(data)):
        for j in range(len(data[0])):
            denominator = max(col_data[j]) - min(col_data[j])
            if denominator == 0:
                output[i][j] = 0
            else:
                output[i][j] = (data[i][j] - min(col_data[j])) / denominator 

    return output