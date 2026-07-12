from urllib.parse import urlparse


AUTHORITY_DOMAINS = [

    "google.com",
    "youtube.com",
    "wikipedia.org",
    "amazon.com",
    "apple.com",
    "microsoft.com",
    "forbes.com",
    "bbc.com",
    "nytimes.com"

]


FORUMS = [

    "reddit.com",
    "quora.com",
    "stackoverflow.com"

]


def calculate_competition(serp_data):

    organic = serp_data.get("organic_results", [])

    authority = 0
    forums = 0

    unique_domains = set()

    for result in organic:

        domain = urlparse(
            result.get("link", "")
        ).netloc.lower()

        unique_domains.add(domain)

        if any(site in domain for site in AUTHORITY_DOMAINS):

            authority += 1

        if any(site in domain for site in FORUMS):

            forums += 1

    score = 0

    # ------------------------------------
    # ORGANIC RESULTS
    # ------------------------------------

    if len(organic) >= 10:

        score += 30

    elif len(organic) >= 8:

        score += 20

    else:

        score += 10

    # ------------------------------------
    # AUTHORITY DOMAINS
    # ------------------------------------

    score += authority * 8

    # ------------------------------------
    # FORUMS (slightly reduce competition)
    # ------------------------------------

    score -= forums * 2

    # ------------------------------------
    # FEATURED SNIPPET
    # ------------------------------------

    if serp_data.get("featured_snippet"):

        score += 10

    # ------------------------------------
    # SHOPPING RESULTS
    # ------------------------------------

    if serp_data.get("shopping_results"):

        score += 8

    # ------------------------------------
    # DOMAIN DIVERSITY
    # ------------------------------------

    score += len(unique_domains)

    # ------------------------------------
    # LIMIT SCORE
    # ------------------------------------

    score = max(0, min(score, 100))

    # ------------------------------------
    # LABEL
    # ------------------------------------

    if score <= 30:

        level = "Low"

    elif score <= 60:

        level = "Medium"

    else:

        level = "High"

    return {

        "score": score,

        "competition_level": level,

        "organic_results": len(organic),

        "authority_domains": authority,

        "forum_results": forums,

        "unique_domains": len(unique_domains)

    }