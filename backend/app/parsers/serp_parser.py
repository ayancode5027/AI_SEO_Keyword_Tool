def parse_serp_results(data):

    # -----------------------------
    # Organic Results
    # -----------------------------
    organic_results = []

    for item in data.get("organic_results", []):

        organic_results.append({
            "position": item.get("position"),
            "title": item.get("title"),
            "link": item.get("link"),
            "snippet": item.get("snippet")
        })

    # -----------------------------
    # People Also Ask
    # -----------------------------
    people_also_ask = []

    for item in data.get("related_questions", []):

        people_also_ask.append({
            "question": item.get("question"),
            "snippet": item.get("snippet"),
            "link": item.get("link")
        })

    # -----------------------------
    # Related Searches
    # -----------------------------
    related_searches = []

    for item in data.get("related_searches", []):

        related_searches.append(
            item.get("query")
        )

    # -----------------------------
    # Featured Snippet
    # -----------------------------
    featured_snippet = None

    if "answer_box" in data:

        featured_snippet = {
            "title": data["answer_box"].get("title"),
            "answer": data["answer_box"].get("answer"),
            "snippet": data["answer_box"].get("snippet"),
            "link": data["answer_box"].get("link")
        }

    # -----------------------------
    # Final Response
    # -----------------------------
    return {

        "keyword": data.get("search_parameters", {}).get("q"),

        "featured_snippet": featured_snippet,

        "people_also_ask": people_also_ask,

        "related_searches": related_searches,

        "organic_results": organic_results

    }