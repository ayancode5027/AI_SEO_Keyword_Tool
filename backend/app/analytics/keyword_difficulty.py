from urllib.parse import urlparse
from app.analytics.scoring import get_label

# ---------------------------------------------------
# AUTHORITY DOMAIN WEIGHTS
# ---------------------------------------------------

AUTHORITY_DOMAINS = {

    "google.com": 12,
    "youtube.com": 11,
    "wikipedia.org": 10,

    "amazon.com": 9,
    "microsoft.com": 9,
    "apple.com": 9,

    "linkedin.com": 8,
    "github.com": 8,

    "forbes.com": 8,
    "bbc.com": 8,
    "nytimes.com": 8,

    "reddit.com": 4,
    "quora.com": 4

}

BRANDS = [

    "apple",
    "microsoft",
    "google",
    "amazon",
    "nike",
    "adidas",
    "tesla",
    "samsung",
    "sony",
    "hp",
    "dell",
    "lenovo"

]

FORUMS = [

    "reddit.com",
    "quora.com",
    "stackoverflow.com"

]


def calculate_kd(serp_data, search_volume):

    score = 0

    authority_sites = 0
    forum_results = 0
    brand_results = 0
    exact_keyword_titles = 0

    featured_snippet = False
    shopping_results = False

    people_also_ask = len(
        serp_data.get("people_also_ask", [])
    )

    organic = serp_data.get("organic_results", [])

    keyword = (
        serp_data.get("search_parameters", {})
        .get("q", "")
        .lower()
    )

    unique_domains = set()

    title_lengths = []

    # ---------------------------------------------------
    # ANALYZE TOP RESULTS
    # ---------------------------------------------------

    for result in organic:

        url = result.get("link", "")

        title = result.get("title", "").lower()

        domain = urlparse(url).netloc.lower()

        unique_domains.add(domain)

        title_lengths.append(len(title))

        # AUTHORITY

        for auth, weight in AUTHORITY_DOMAINS.items():

            if auth in domain:

                authority_sites += 1
                score += weight
                break

        # FORUMS

        if any(forum in domain for forum in FORUMS):

            forum_results += 1

            score -= 2

        # BRANDS

        if any(brand in domain for brand in BRANDS):

            brand_results += 1

            score += 2

        # EXACT MATCH

        if keyword and keyword in title:

            exact_keyword_titles += 1

            score += 1

    # ---------------------------------------------------
    # FEATURED SNIPPET
    # ---------------------------------------------------

    if serp_data.get("featured_snippet"):

        featured_snippet = True

        score += 6

    # ---------------------------------------------------
    # SHOPPING
    # ---------------------------------------------------

    if serp_data.get("shopping_results"):

        shopping_results = True

        score += 5

    # ---------------------------------------------------
    # PEOPLE ALSO ASK
    # ---------------------------------------------------

    score += min(people_also_ask, 5)

    # ---------------------------------------------------
    # SEARCH VOLUME
    # ---------------------------------------------------

    volume = search_volume.get("volume")

    if isinstance(volume, int):

        if volume >= 1000000:
            score += 12

        elif volume >= 100000:
            score += 9

        elif volume >= 10000:
            score += 6

        elif volume >= 1000:
            score += 3

    # ---------------------------------------------------
    # DOMAIN DIVERSITY
    # ---------------------------------------------------

    diversity = len(unique_domains)

    if diversity <= 5:

        score += 6

    elif diversity <= 8:

        score += 3

    # ---------------------------------------------------
    # TITLE QUALITY
    # ---------------------------------------------------

    average_title = 0

    if title_lengths:

        average_title = sum(title_lengths) / len(title_lengths)

        if average_title > 65:

            score += 2

    # ---------------------------------------------------
    # NORMALIZATION
    # ---------------------------------------------------

    score = round(score * 0.80)

    if score > 100:
        score = 100

    if score < 0:
        score = 0

    # ---------------------------------------------------
    # LABEL
    # ---------------------------------------------------

    if score <= 20:
        label = "Very Easy"

    elif score <= 40:
        label = "Easy"

    elif score <= 60:
        label = "Medium"

    elif score <= 80:
        label = "Hard"

    else:
        label = "Very Hard"

    return {

        "score": score,

        "label": label,

        "confidence": 90,

        "details": {

            "authority_sites": authority_sites,

            "brands": brand_results,

            "forums": forum_results,

            "featured_snippet": featured_snippet,

            "shopping_results": shopping_results,

            "people_also_ask": people_also_ask,

            "exact_keyword_titles": exact_keyword_titles,

            "unique_domains": diversity,

            "average_title_length": round(average_title, 2),

            "search_volume": volume

        }

    }