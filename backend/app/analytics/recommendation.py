def generate_recommendation(
    kd,
    intent,
    competition,
    opportunity,
    search_volume
):

    kd_score = kd.get("score", 50)
    volume = search_volume.get("volume") or 0
    opportunity_score = opportunity.get("score", 50)

    # -----------------------------
    # MAIN RECOMMENDATION
    # -----------------------------

    if kd_score <= 25 and volume >= 1000:
        recommendation = "Excellent keyword to target."

    elif kd_score <= 40 and volume >= 500:
        recommendation = "Good opportunity with moderate competition."

    elif kd_score <= 60:
        recommendation = "Can rank with quality SEO and backlinks."

    elif kd_score <= 80:
        recommendation = "Competitive keyword. Strong content is required."

    else:
        recommendation = "Very competitive keyword. Consider targeting long-tail variations."

    # -----------------------------
    # PRIORITY
    # -----------------------------

    if opportunity_score >= 75:
        priority = "High"

    elif opportunity_score >= 50:
        priority = "Medium"

    else:
        priority = "Low"

    # -----------------------------
    # RETURN
    # -----------------------------

    return {

        "recommendation": recommendation,

        "priority": priority

    }