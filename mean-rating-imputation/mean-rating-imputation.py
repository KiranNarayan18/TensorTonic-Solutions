def mean_rating_imputation(ratings_matrix: list, mode: str) -> list:
    """
    Returns a copy with missing ratings replaced by user or item means.
    """
    # Write code here
    
    if mode == 'item':
        ratings_matrix = [list(i) for i in zip(*ratings_matrix)]

    ratings = []
    for ele in ratings_matrix:
        total = sum(x for x in ele if x != 0)
        count = sum(x != 0 for x in ele)
        mean = total / count if count else 0

        ratings.append( [mean if x == 0 else x for x in ele])

    if mode == 'item':
        ratings = [list(i) for i in zip(*ratings)]

    return ratings