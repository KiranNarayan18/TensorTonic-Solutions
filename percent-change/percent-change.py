def percent_change(series: list) -> list:
    """
    Returns the fractional change between consecutive values.
    """
    # Write code here
    p = [(series[i] - series[i-1])/series[i-1] if series[i-1] != 0 else 0.0 for i in range(1, len(series))]

    return p