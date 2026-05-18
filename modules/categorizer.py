import pandas as pd

# Dictionary with categories and matching keywords
CATEGORY_KEYWORDS = {
    "Food": [
        "kfc", "mcdonald", "burger king", "subway",
        "food", "restaurant", "cafe", "coffee",
        "edeka", "aldi", "lidl", "tesco", "grocery"
    ],

    "Transport": [
        "grab", "uber", "bolt", "ride",
        "shell", "petronas", "gas", "fuel",
        "train", "bus", "taxi"
    ],

    "Shopping": [
        "uniqlo", "zara", "h&m", "shopping",
        "amazon", "ebay", "nike", "adidas"
    ],

    "Entertainment": [
        "netflix", "spotify", "youtube",
        "steam", "playstation", "subscription",
        "cinema"
    ],

    "Health": [
        "pharmacy", "clinic", "hospital",
        "watsons", "guardian"
    ],

    "Bills": [
        "electricity", "internet", "wifi",
        "phone bill", "utility"
    ],

    "Travel": [
        "hotel", "airbnb", "booking",
        "flight", "airasia", "malaysia airlines"
    ]
}


def categorize_transaction(description):
    desc = str(description).lower()

    for category, keywords in CATEGORY_KEYWORDS.items():
        if any(keyword in desc for keyword in keywords):
            return category

    return "Other"


def apply_categorization(df):
    df['Category'] = df['Description'].apply(categorize_transaction)
    return df