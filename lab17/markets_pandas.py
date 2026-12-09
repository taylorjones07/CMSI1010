
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Read the CSV file using Pandas
markets = pd.read_csv(
    Path(__file__).with_name("farmers_markets.csv")
)

PRODUCTS = [
    "Tofu", "Bakedgoods", "Cheese", "Crafts",
    "Flowers", "Eggs", "Seafood", "Herbs",
    "Vegetables", "Honey", "Jams", "Maple",
    "Meat", "Nursery", "Nuts", "Plants",
    "Poultry", "Prepared", "Soap", "Trees",
    "Wine", "Coffee", "Beans", "Fruits",
    "Grains", "Juices", "Mushrooms",
    "PetFood", "WildHarvested"
]


def market_names_in_state(state):
    return markets.loc[
        markets["State"] == state, "MarketName"
    ].tolist()


def market_counts_by_state():
    return markets["State"].value_counts()


def markets_selling_nuts():
    return markets[markets["Nuts"] == "Y"]


def markets_in_maine_selling_nuts_but_not_seafood():
    return markets[
        (markets["State"] == "Maine")
        & (markets["Nuts"] == "Y")
        & (markets["Seafood"] == "N")
    ]


# Cities with multiple farmers markets
def cities_with_multiple_markets():
    city_counts = markets.groupby(["city", "State"]).size()
    return city_counts[city_counts > 1]


# State with the most farmers markets
def state_with_most_markets():
    return market_counts_by_state().idxmax()


# Average number of markets per state
def average_markets_per_state():
    return market_counts_by_state().mean()


# Percentage of markets accepting SNAP
def snap_percentages_by_state():
    return (
        markets["SNAP"].eq("Y")
        .groupby(markets["State"])
        .mean() * 100
    )


def state_with_highest_snap_percentage():
    return snap_percentages_by_state().idxmax()


# Most commonly sold products
def most_common_products():
    return (
        markets[PRODUCTS]
        .eq("Y")
        .sum()
        .sort_values(ascending=False)
    )


# Organic markets in California
def organic_california_markets():
    return markets[
        (markets["State"] == "California")
        & (markets["Organic"] == "Y")
    ]


# Markets selling flowers and honey
def markets_selling_flowers_and_honey():
    return markets[
        (markets["Flowers"] == "Y")
        & (markets["Honey"] == "Y")
    ]


def plot_market_histogram():
    state_counts = market_counts_by_state()

    plt.figure(figsize=(12, 6))
    state_counts.plot(kind="bar", color="seagreen")
    plt.xticks(rotation=90)
    plt.xlabel("State")
    plt.ylabel("Number of Farmers Markets")
    plt.title("Farmers Markets by State")
    plt.tight_layout()
    plt.show()


def plot_common_products():
    products = most_common_products().head(10)

    plt.figure(figsize=(10, 6))
    products.plot(kind="barh", color="pink")
    plt.gca().invert_yaxis()
    plt.xlabel("Number of Farmers Markets")
    plt.title("Top 10 Farmers Market Products")
    plt.tight_layout()
    plt.show()


def plot_snap_percentages():
    percentages = snap_percentages_by_state()
    percentages = percentages.sort_values(
        ascending=False
    ).head(10)

    plt.figure(figsize=(10, 6))
    percentages.plot(kind="bar", color="skyblue")
    plt.xticks(rotation=45)
    plt.xlabel("State")
    plt.ylabel("Percentage Accepting SNAP")
    plt.title("Top 10 States Accepting SNAP")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    print("Total markets:", len(markets))

    print("California markets:",
          len(market_names_in_state("California")))

    print("Alaska markets:",
          len(market_names_in_state("Alaska")))

    print("Markets selling nuts:",
          len(markets_selling_nuts()))

    print("Maine markets selling nuts but not seafood:",
          len(markets_in_maine_selling_nuts_but_not_seafood()))

    print("Cities with multiple markets:")
    print(cities_with_multiple_markets())

    print("State with the most markets:",
          state_with_most_markets())

    print("Average markets per state:",
          round(average_markets_per_state(), 2))

    print("State with highest SNAP percentage:",
          state_with_highest_snap_percentage())

    print("Most common products:")
    print(most_common_products())

    print("Organic California markets:",
          len(organic_california_markets()))

    print("Markets selling flowers and honey:",
          len(markets_selling_flowers_and_honey()))

    plot_market_histogram()
    plot_common_products()
    plot_snap_percentages()
