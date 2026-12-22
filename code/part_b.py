import sys
sys.path.insert(0, ".")

import os
import pandas as pd

from helpers import fmt

# Import cleaning function from Part A
from part_a import prepare_data


# ---------------------------------------
# FUNCTION: PERFORM PART B ANALYSIS
# ---------------------------------------

def analyse_part_b():

    # STEP 1: Load cleaned Tier-2 data

    cleaned_data, tier2_data, part_a_results = prepare_data()


    # STEP 2: Calculate state-level indicators

    state_district_counts = tier2_data.groupby(
        "state"
    )["district_id"].count()

    state_mean_growth = tier2_data.groupby(
        "state"
    )["growth_pct"].mean()

    state_mean_literacy = tier2_data.groupby(
        "state"
    )["literacy_pct"].mean()

    state_mean_internet = tier2_data.groupby(
        "state"
    )["internet_users_pct"].mean()


    # STEP 3: Combine state-level calculations

    state_table = pd.DataFrame({

        "districts": state_district_counts,

        "mean_growth_pct": state_mean_growth,

        "mean_literacy_pct": state_mean_literacy,

        "mean_internet_pct": state_mean_internet

    })


    # STEP 4: Sort table by growth descending

    state_table = state_table.sort_values(
        by="mean_growth_pct",
        ascending=False
    )


    # STEP 5: Calculate state count

    state_count_tier2 = len(state_table)


    # STEP 6: Identify top state by growth

    growth_sorted = state_table.sort_values(
        by="mean_growth_pct",
        ascending=False
    )

    top_state_by_growth = growth_sorted.index[0]

    top_state_growth_pct = growth_sorted.iloc[0][
        "mean_growth_pct"
    ]


    # STEP 7: Identify top state by literacy

    literacy_sorted = state_table.sort_values(
        by="mean_literacy_pct",
        ascending=False
    )

    top_state_by_literacy = literacy_sorted.index[0]

    top_state_literacy_pct = literacy_sorted.iloc[0][
        "mean_literacy_pct"
    ]


    # STEP 8: Identify top state by internet

    internet_sorted = state_table.sort_values(
        by="mean_internet_pct",
        ascending=False
    )

    top_state_by_internet = internet_sorted.index[0]

    top_state_internet_pct = internet_sorted.iloc[0][
        "mean_internet_pct"
    ]


    # STEP 9: Define correlation indicators

    indicators = [
        "growth_pct",
        "literacy_pct",
        "internet_users_pct",
        "per_capita_income_inr"
    ]


    # STEP 10: Calculate correlation matrix

    correlation_matrix = tier2_data[
        indicators
    ].corr()


    # STEP 11: Extract required correlations

    corr_growth_literacy = correlation_matrix.loc[
        "growth_pct",
        "literacy_pct"
    ]

    corr_growth_internet = correlation_matrix.loc[
        "growth_pct",
        "internet_users_pct"
    ]

    corr_literacy_internet = correlation_matrix.loc[
        "literacy_pct",
        "internet_users_pct"
    ]

    corr_internet_income = correlation_matrix.loc[
        "internet_users_pct",
        "per_capita_income_inr"
    ]

    corr_literacy_income = correlation_matrix.loc[
        "literacy_pct",
        "per_capita_income_inr"
    ]


    # STEP 12: Identify correlations above 0.70

    high_correlation_pairs = []

    for i in range(len(indicators)):

        for j in range(i + 1, len(indicators)):

            indicator_1 = indicators[i]

            indicator_2 = indicators[j]

            correlation_value = correlation_matrix.loc[
                indicator_1,
                indicator_2
            ]

            if abs(correlation_value) > 0.70:

                pair_name = (
                    f"{indicator_1} & {indicator_2}"
                )

                high_correlation_pairs.append(
                    pair_name
                )


    # STEP 13: Count high-correlation pairs

    pairs_above_0_70_count = len(
        high_correlation_pairs
    )

    if pairs_above_0_70_count > 0:

        pairs_above_0_70 = "; ".join(
            high_correlation_pairs
        )

    else:

        pairs_above_0_70 = "none"


    # STEP 14: Store all required results

    results = {

        "state_count_tier2":
            state_count_tier2,

        "top_state_by_growth":
            top_state_by_growth,

        "top_state_growth_pct":
            top_state_growth_pct,

        "top_state_by_literacy":
            top_state_by_literacy,

        "top_state_literacy_pct":
            top_state_literacy_pct,

        "top_state_by_internet":
            top_state_by_internet,

        "top_state_internet_pct":
            top_state_internet_pct,

        "corr_growth_literacy":
            corr_growth_literacy,

        "corr_growth_internet":
            corr_growth_internet,

        "corr_literacy_internet":
            corr_literacy_internet,

        "corr_internet_income":
            corr_internet_income,

        "corr_literacy_income":
            corr_literacy_income,

        "pairs_above_0_70":
            pairs_above_0_70,

        "pairs_above_0_70_count":
            pairs_above_0_70_count

    }

    return state_table, correlation_matrix, results


# ---------------------------------------
# MAIN PROGRAM
# ---------------------------------------

if __name__ == "__main__":

    state_table, correlation_matrix, results = analyse_part_b()

    # Create output folder
    os.makedirs("outputs", exist_ok=True)


    # Save state-level CSV

    state_table.to_csv(
        "outputs/part_b_state_table.csv",
        index_label="state",
        float_format="%.4f"
    )


    # Save correlation CSV

    correlation_matrix.to_csv(
        "outputs/part_b_correlation.csv",
        index_label="indicator",
        float_format="%.4f"
    )


    # Save Part B results

    with open(
        "outputs/part_b_results.txt",
        "w",
        encoding="utf-8"
    ) as file:

        for key, value in results.items():

            file.write(
                f"{key} = {fmt(value)}\n"
            )


    print("PART B COMPLETED SUCCESSFULLY!")

    print("Results saved to: outputs/part_b_results.txt")

    print("State table saved to: outputs/part_b_state_table.csv")

    print("Correlation saved to: outputs/part_b_correlation.csv")

    print("Total Results:", len(results))
