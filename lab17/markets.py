
import csv
from collections import Counter
from itertools import combinations
from pathlib import Path
import matplotlib.pyplot as plt

# Read the CSV file
with open(Path(__file__).with_name("farmers_markets.csv"),
          "r", encoding="utf-8-sig", newline="") as file:
    markets = [row for row in csv.DictReader(file)]


def california_market_names():
    return [m["MarketName"] for m in markets
            if m["State"] == "California"]


def alaska_market_names():
    return [m["MarketName"] for m in markets
            if m["State"] == "Alaska"]


def market_names_in_state(state):
    return [m["MarketName"] for m in markets
            if m["State"] == state]


def markets_selling_nuts():
    return [m for m in markets if m["Nuts"] == "Y"]


def markets_in_maine_selling_nuts_but_not_seafood():
    return [
        m for m in markets
        if m["State"] == "Maine"
        and m["Nuts"] == "Y"
        and m["Seafood"] == "N"
    ]


def markets_with_you_tube_west_of_100():
    return [
        (m["MarketName"], m["street"], m["city"], m["zip"])
        for m in markets
        if m["x"] and float(m["x"]) < -100
        and m["Youtube"] != ""
    ]


def market_counts_by_state():
    return dict(Counter(m["State"] for m in markets))


def plot_market_histogram():
    state_counts = market_counts_by_state()

    plt.figure(figsize=(12, 6))
    plt.bar(state_counts.keys(), state_counts.values())
    plt.xticks(rotation=90)
    plt.xlabel("State")
    plt.ylabel("Number of Farmers Markets")
    plt.title("Farmers Markets by State")
    plt.tight_layout()
    plt.show()


# Challenge: Cities with multiple farmers markets
def cities_with_multiple_markets():
    city_counts = Counter(
        (m["city"], m["State"]) for m in markets if m["city"]
    )

    return {
        city: count
        for city, count in city_counts.items()
        if count > 1
    }


# Challenge: State with the most farmers markets
def state_with_most_markets():
    state_counts = market_counts_by_state()
    return max(state_counts, key=state_counts.get)


# Challenge: Average number of markets per state
def average_markets_per_state():
    state_counts = market_counts_by_state()
    return sum(state_counts.values()) / len(state_counts)


# Challenge: Percentage of markets accepting SNAP
def snap_percentages_by_state():
    state_counts = market_counts_by_state()

    snap_counts = Counter(
        m["State"] for m in markets if m["SNAP"] == "Y"
    )

    return {
        state: snap_counts[state] / count * 100
        for state, count in state_counts.items()
    }


def state_with_highest_snap_percentage():
    percentages = snap_percentages_by_state()
    return max(percentages, key=percentages.get)


# Products listed in the CSV file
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


# Challenge: Most commonly sold products
def most_common_products():
    counts = Counter({
        product: sum(m[product] == "Y" for m in markets)
        for product in PRODUCTS
    })

    return counts.most_common()


# Additional query: Organic markets in California
def organic_california_markets():
    return [
        m["MarketName"] for m in markets
        if m["State"] == "California"
        and m["Organic"] == "Y"
    ]


# Additional query: Markets selling flowers and honey
def markets_selling_flowers_and_honey():
    return [
        m["MarketName"] for m in markets
        if m["Flowers"] == "Y" and m["Honey"] == "Y"
    ]


# Challenge: Use itertools to find common product pairs
def most_common_product_pairs():
    pair_counts = Counter()

    for market in markets:
        sold = [
            product for product in PRODUCTS
            if market[product] == "Y"
        ]

        pair_counts.update(combinations(sold, 2))

    return pair_counts.most_common(10)


def plot_common_products():
    products = most_common_products()[:10]
    names, counts = zip(*products)

    plt.figure(figsize=(10, 6))
    plt.barh(names, counts)
    plt.gca().invert_yaxis()
    plt.xlabel("Number of Markets")
    plt.title("Top 10 Farmers Market Products")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    print("Total markets:", len(markets))
    print("California markets:", len(california_market_names()))
    print("Alaska markets:", len(alaska_market_names()))
    print("Markets selling nuts:", len(markets_selling_nuts()))

    print("Maine markets selling nuts but not seafood:",
          len(markets_in_maine_selling_nuts_but_not_seafood()))

    print("Markets with YouTube west of 100 degrees:",
          markets_with_you_tube_west_of_100())

    print("Cities with multiple markets:",
          cities_with_multiple_markets())

    print("State with the most markets:",
          state_with_most_markets())

    print("Average markets per state:",
          round(average_markets_per_state(), 2))

    print("State with highest SNAP percentage:",
          state_with_highest_snap_percentage())

    print("Most common products:", most_common_products())

    print("Organic California markets:",
          len(organic_california_markets()))

    print("Markets selling flowers and honey:",
          len(markets_selling_flowers_and_honey()))

    print("Most common product pairs:",
          most_common_product_pairs())

    plot_market_histogram()
    plot_common_products()
