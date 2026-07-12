import os

from google.ads.googleads.client import GoogleAdsClient
from google.ads.googleads.errors import GoogleAdsException


def get_search_volume(keyword: str):

    try:

        config = {
            "developer_token": os.getenv("GOOGLE_ADS_DEVELOPER_TOKEN"),
            "client_id": os.getenv("GOOGLE_ADS_CLIENT_ID"),
            "client_secret": os.getenv("GOOGLE_ADS_CLIENT_SECRET"),
            "refresh_token": os.getenv("GOOGLE_ADS_REFRESH_TOKEN"),
            "login_customer_id": os.getenv("GOOGLE_ADS_LOGIN_CUSTOMER_ID"),
            "use_proto_plus": True,
        }

        client = GoogleAdsClient.load_from_dict(config)

        keyword_plan_service = client.get_service("KeywordPlanIdeaService")

        customer_id = os.getenv("GOOGLE_ADS_CUSTOMER_ID")

        request = client.get_type("GenerateKeywordHistoricalMetricsRequest")

        request.customer_id = customer_id
        request.keywords.append(keyword)

        # United States
        request.geo_target_constants.append("geoTargetConstants/2840")

        # English
        request.language = "languageConstants/1000"

        response = keyword_plan_service.generate_keyword_historical_metrics(
            request=request
        )

        print("\n========== GOOGLE ADS RESPONSE ==========")
        print(response)
        print("=========================================\n")

        if len(response.results) == 0:

            print("No keyword results returned.")

            return {
                "volume": None,
                "competition": None,
                "low_top_of_page_bid": None,
                "high_top_of_page_bid": None,
                "provider": "Google Ads"
            }

        result = response.results[0]

        print("Keyword:", result.text)

        if hasattr(result, "keyword_metrics"):
            print("Keyword Metrics:")
            print(result.keyword_metrics)
        else:
            print("No keyword_metrics object found.")

        metrics = result.keyword_metrics

        monthly = getattr(metrics, "avg_monthly_searches", None)

        competition = (
            metrics.competition.name
            if getattr(metrics, "competition", None)
            else None
        )

        low_bid = (
            metrics.low_top_of_page_bid_micros / 1_000_000
            if getattr(metrics, "low_top_of_page_bid_micros", None)
            else None
        )

        high_bid = (
            metrics.high_top_of_page_bid_micros / 1_000_000
            if getattr(metrics, "high_top_of_page_bid_micros", None)
            else None
        )

        print("Average Monthly Searches:", monthly)
        print("Competition:", competition)
        print("Low Bid:", low_bid)
        print("High Bid:", high_bid)

        return {
            "volume": monthly,
            "competition": competition,
            "low_top_of_page_bid": low_bid,
            "high_top_of_page_bid": high_bid,
            "provider": "Google Ads"
        }

    except GoogleAdsException as ex:

        print("\n========== GOOGLE ADS EXCEPTION ==========")

        for error in ex.failure.errors:
            print(error.message)

        print("==========================================\n")

        return {
            "volume": None,
            "competition": None,
            "low_top_of_page_bid": None,
            "high_top_of_page_bid": None,
            "provider": "Google Ads"
        }

    except Exception as ex:

        print("\n========== PYTHON EXCEPTION ==========")
        print(ex)
        print("======================================\n")

        return {
            "volume": None,
            "competition": None,
            "low_top_of_page_bid": None,
            "high_top_of_page_bid": None,
            "provider": "Google Ads"
        }