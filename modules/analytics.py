import pandas as pd


def calculate_metrics(df):
    """
    Calculates basic statistics from the transaction DataFrame.
    """
    total_spending = df['Amount'].sum()
    total_transactions = len(df)

    # Average transaction amount
    avg_per_transaction = df['Amount'].mean()

    # Find the category where the user spent the most
    # We group by Category, sum the Amounts, and find the lowest value (most negative)
    category_totals = df.groupby('Category')['Amount'].sum()
    biggest_category = category_totals.idxmin() if not category_totals.empty else "N/A"

    return {
        "total_spending": total_spending,
        "total_transactions": total_transactions,
        "avg_per_transaction": avg_per_transaction,
        "biggest_category": biggest_category
    }


def get_category_totals(df):
    """
    Returns a DataFrame grouped by category with absolute values for easy charting.
    """
    # Group by category and sum the amounts
    totals = df.groupby('Category')['Amount'].sum().reset_index()

    # Convert negative expense numbers to positive for cleaner charts
    totals['Amount'] = totals['Amount'].abs()
    return totals