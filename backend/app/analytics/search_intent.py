def detect_intent(serp_data):

    shopping = serp_data.get("shopping_results", [])
    featured = serp_data.get("featured_snippet")
    people_also_ask = serp_data.get("people_also_ask", [])
    organic = serp_data.get("organic_results", [])

    # -----------------------------------------
    # SHOPPING RESULTS
    # -----------------------------------------

    if shopping:

        return {

            "type": "Commercial",

            "confidence": 95,

            "reason": "Google Shopping results detected."

        }

    # -----------------------------------------
    # ANALYZE TOP RESULTS
    # -----------------------------------------

    commercial_score = 0
    informational_score = 0
    navigational_score = 0

    commercial_words = [

        "buy",
        "price",
        "deal",
        "sale",
        "discount",
        "shop",
        "best",
        "review",
        "vs",
        "compare"

    ]

    informational_words = [

        "how",
        "guide",
        "tutorial",
        "tips",
        "learn",
        "what",
        "why",
        "when"

    ]

    navigational_words = [

        "login",
        "official",
        "homepage",
        "download",
        "contact"

    ]

    for result in organic[:5]:

        text = (
            result.get("title", "") +
            " " +
            result.get("snippet", "")
        ).lower()

        for word in commercial_words:

            if word in text:
                commercial_score += 1

        for word in informational_words:

            if word in text:
                informational_score += 1

        for word in navigational_words:

            if word in text:
                navigational_score += 1

    # -----------------------------------------
    # EXTRA GOOGLE SIGNALS
    # -----------------------------------------

    if featured:

        informational_score += 2

    if len(people_also_ask) >= 3:

        informational_score += 2

    # -----------------------------------------
    # DECISION
    # -----------------------------------------

    scores = {

        "Commercial": commercial_score,

        "Informational": informational_score,

        "Navigational": navigational_score

    }

    intent = max(scores, key=scores.get)

    confidence = min(60 + scores[intent] * 8, 95)

    if scores[intent] == 0:

        intent = "Mixed"

        confidence = 60

    return {

        "type": intent,

        "confidence": confidence,

        "reason": "Intent determined from Google SERP signals."

    }