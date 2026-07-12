from app.analytics.keyword_difficulty import calculate_kd
from app.analytics.search_intent import detect_intent
from app.analytics.competition import calculate_competition
from app.analytics.opportunity import calculate_opportunity
from app.analytics.recommendation import generate_recommendation


def analyze_keyword(keyword, serp_data, search_volume):

    # ------------------------------------
    # CALCULATE ALL METRICS
    # ------------------------------------

    kd = calculate_kd(
        serp_data,
        search_volume
    )

    intent = detect_intent(
        serp_data
    )

    competition = calculate_competition(
        serp_data
    )

    opportunity = calculate_opportunity(
        serp_data,
        kd,
        competition
    )

    recommendation = generate_recommendation(
        kd,
        intent,
        competition,
        opportunity,
        search_volume
    )

    # ------------------------------------
    # CLEAN RESPONSE
    # ------------------------------------

    return {

        "keyword": keyword,

        "search_volume": search_volume,

        "keyword_difficulty": {
            "score": kd["score"],
            "label": kd["label"]
        },

        "competition": {
            "level": competition["competition_level"]
        },

        "intent": {
            "type": intent["type"]
        },

        "opportunity": {
            "score": opportunity["score"],
            "label": opportunity["label"]
        },

        "recommendation": recommendation

    }