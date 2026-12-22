import sys
sys.path.insert(0, ".")

import os
import pandas as pd

from helpers import fmt, count_distinct
from part_a import prepare_data


# ---------------------------------------
# FUNCTION: PERFORM PART C ANALYSIS
# ---------------------------------------

def analyse_part_c():

    # STEP 1: Load cleaned Tier-2 data

    cleaned_data, tier2_data, part_a_results = prepare_data()

    scoring_data = tier2_data.copy()


    # STEP 2: Calculate growth z-score

    scoring_data["z_growth"] = (
        scoring_data["growth_pct"]
        - scoring_data["growth_pct"].mean()
    ) / scoring_data["growth_pct"].std()


    # STEP 3: Calculate literacy z-score

    scoring_data["z_literacy"] = (
        scoring_data["literacy_pct"]
        - scoring_data["literacy_pct"].mean()
    ) / scoring_data["literacy_pct"].std()


    # STEP 4: Calculate internet z-score

    scoring_data["z_internet"] = (
        scoring_data["internet_users_pct"]
        - scoring_data["internet_users_pct"].mean()
    ) / scoring_data["internet_users_pct"].std()


    # STEP 5: Calculate base weighted score

    scoring_data["score"] = (
        0.40 * scoring_data["z_growth"]
        + 0.30 * scoring_data["z_literacy"]
        + 0.30 * scoring_data["z_internet"]
    )


    # STEP 6: Rank all districts

    ranked_data = scoring_data.sort_values(
        by="score",
        ascending=False
    )


    # STEP 7: Create top 10 shortlist

    required_columns = [
        "district_id",
        "state",
        "district",
        "z_growth",
        "z_literacy",
        "z_internet",
        "score"
    ]

    top10 = ranked_data[
        required_columns
    ].head(10).copy()


    # STEP 8: Define alternative weights

    alternative_weights = {

        "growth": (0.60, 0.20, 0.20),

        "literacy": (0.20, 0.50, 0.30),

        "digital": (0.25, 0.25, 0.50)

    }


    # STEP 9: Base shortlist IDs

    base_ids = set(
        top10["district_id"]
    )


    # STEP 10: Calculate alternative shortlists

    alternative_ids = {}

    for model, weights in alternative_weights.items():

        w_growth, w_literacy, w_internet = weights

        score_column = f"score_{model}"

        scoring_data[score_column] = (
            w_growth * scoring_data["z_growth"]
            + w_literacy * scoring_data["z_literacy"]
            + w_internet * scoring_data["z_internet"]
        )

        alternative_ranking = scoring_data.sort_values(
            by=score_column,
            ascending=False
        )

        alternative_top10 = alternative_ranking.head(10)

        alternative_ids[model] = set(
            alternative_top10["district_id"]
        )


    # STEP 11: Calculate shortlist overlaps

    overlap_with_base_growth = len(
        base_ids & alternative_ids["growth"]
    )

    overlap_with_base_literacy = len(
        base_ids & alternative_ids["literacy"]
    )

    overlap_with_base_digital = len(
        base_ids & alternative_ids["digital"]
    )


    # STEP 12: Identify stable districts

    stable_ids = (
        base_ids
        & alternative_ids["growth"]
        & alternative_ids["literacy"]
        & alternative_ids["digital"]
    )

    stable_in_all_four_
