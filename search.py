from duckduckgo_search import DDGS


def get_live_news_context(sport_name):

    search_query = (
        f"{sport_name} latest tournament results "
        f"championship winners news 2026"
    )

    retrieved_texts = []

    try:

        with DDGS() as ddgs:

            results = ddgs.text(
                search_query,
                max_results=3
            )

            for index, result in enumerate(
                results,
                start=1
            ):

                title = result.get(
                    "title",
                    "No Title"
                )

                snippet = result.get(
                    "body",
                    "No Content"
                )

                retrieved_texts.append(
                    f"""
Web Source {index}:
{title}

Snippet:
{snippet}
"""
                )

    except Exception as error:

        print(
            f"Search failed: {error}"
        )

        return (
            "No live web updates available."
        )

    return "\n".join(
        retrieved_texts
    )