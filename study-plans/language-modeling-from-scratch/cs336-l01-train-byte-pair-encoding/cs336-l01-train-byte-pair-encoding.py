def merge_pair(sequence, left_id, right_id, new_id):
    new_sequence = []
    i = 0

    while i < len(sequence):
        if (
            i + 1 < len(sequence)
            and sequence[i] == left_id
            and sequence[i + 1] == right_id
        ):
            new_sequence.append(new_id)
            i += 2
        else:
            new_sequence.append(sequence[i])
            i += 1

    return new_sequence


def train_bpe(corpus: list[str], vocab_size: int) -> dict:
    """
    Returns a dictionary of learned vocab entries and ordered merges.
    """

    # Step 1: Convert strings into UTF-8 byte token IDs
    data = [list(text.encode("utf-8")) for text in corpus]

    # Initialize the original 256 tokens
    token_bytes = {
        i: bytes([i]) for i in range(256)
    }

    vocab = []
    merges = []

    next_id = 256

    # Step 2-6: Repeatedly find and merge the best pair
    while next_id < vocab_size:

        # Step 2: Count adjacent pairs
        pairs = {}

        for doc in data:
            for a, b in zip(doc, doc[1:]):
                pair = (a, b)
                pairs[pair] = pairs.get(pair, 0) + 1

        # Stop if no adjacent pairs exist
        if not pairs:
            break

        # Step 3: Select the best pair
        best_pair = max(
            pairs,
            key=lambda p: (
                pairs[p],
                token_bytes[p[0]],
                token_bytes[p[1]]
            )
        )

        left_id, right_id = best_pair

        # Step 4: Create a new token ID
        new_id = next_id

        # Merge the selected pair in every document
        data = [
            merge_pair(doc, left_id, right_id, new_id)
            for doc in data
        ]

        # Step 5: Update token byte representation
        token_bytes[new_id] = (
            token_bytes[left_id] + token_bytes[right_id]
        )

        # Store learned vocabulary
        vocab.append([
            new_id,
            list(token_bytes[new_id])
        ])

        # Store merge history
        merges.append([
            left_id,
            right_id,
            new_id
        ])

        # Move to the next token ID
        next_id += 1

    return {
        "vocab": vocab,
        "merges": merges
    }