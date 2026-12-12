def remove_stopwords(tokens: list, stopwords: list) -> list:
    """
    Returns a list of tokens.
    """
    # Write code here
    return [i for i in tokens if i not in set(stopwords)]
    # return list(filter(lambda x: x not in stopwords, tokens))