
def keyword_score(
    query,
    text
):

    count = 0

    query_words = (
        query.lower().split()
    )

    for word in query_words:

        if word in text.lower():
            count += 1

    return count


def rerank_results(
    query,
    documents
):

    ranked = sorted(
        documents,

        key=lambda doc:
        keyword_score(
            query,
            doc["document"]
        ),

        reverse=True
    )

    return ranked