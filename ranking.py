def rank_candidates(similarity_scores):

    ranked_candidates = sorted(
        similarity_scores.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return ranked_candidates
