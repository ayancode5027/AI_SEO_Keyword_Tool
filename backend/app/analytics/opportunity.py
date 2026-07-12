def calculate_opportunity(serp_data, kd, competition):

    score = 100

    # KD impact
    kd_score = kd.get("score", 50)

    score -= kd_score * 0.6

    # Competition impact
    level = competition.get("competition_level", "Medium")

    if level == "High":
        score -= 20

    elif level == "Medium":
        score -= 10

    # Search result count
    organic = len(serp_data.get("organic_results", []))

    if organic < 5:
        score += 10

    elif organic > 8:
        score -= 5

    # Clamp score
    if score > 100:
        score = 100

    if score < 0:
        score = 0

    # Label
    if score >= 75:
        label = "Excellent"

    elif score >= 55:
        label = "Good"

    elif score >= 35:
        label = "Average"

    else:
        label = "Poor"

    return {

        "score": round(score),

        "label": label

    }