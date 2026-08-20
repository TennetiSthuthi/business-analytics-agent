from langchain.tools import tool
import pandas as pd


@tool
def analyze_sales_data(question: str) -> str:
    """
    Analyze the sales dataset and answer business-related questions.

    Use this tool for questions about revenue, profit, units sold,
    products, regions, salespeople, customers, and sales channels.
    """

    df = pd.read_csv("data/sales.csv")
    question = question.lower().strip()

    # -------------------------
    # TOTALS
    # -------------------------

    if "total revenue" in question:
        return f"Total revenue is ${df['revenue'].sum():,.2f}."

    if "total profit" in question:
        return f"Total profit is ${df['profit'].sum():,.2f}."

    if "total units" in question or "units sold" in question:
        return f"Total units sold are {df['units_sold'].sum():,}."

    # -------------------------
    # AVERAGES
    # -------------------------

    if "average revenue" in question:
        return f"Average revenue per sale is ${df['revenue'].mean():,.2f}."

    if "average profit" in question:
        return f"Average profit per sale is ${df['profit'].mean():,.2f}."

    if "average discount" in question:
        return f"The average discount is {df['discount_pct'].mean():.2f}%."

    # -------------------------
    # BEST PRODUCT
    # -------------------------

    if "product" in question and (
        "most revenue" in question
        or "highest revenue" in question
        or "best revenue" in question
    ):
        product_revenue = df.groupby("product")["revenue"].sum()
        best_product = product_revenue.idxmax()
        revenue = product_revenue.max()

        return (
            f"{best_product} generated the most revenue "
            f"with ${revenue:,.2f}."
        )

    if "product" in question and (
        "most profit" in question
        or "highest profit" in question
        or "best profit" in question
    ):
        product_profit = df.groupby("product")["profit"].sum()
        best_product = product_profit.idxmax()
        profit = product_profit.max()

        return (
            f"{best_product} generated the most profit "
            f"with ${profit:,.2f}."
        )

    # -------------------------
    # BEST REGION
    # -------------------------

    if "region" in question and (
        "most revenue" in question
        or "highest revenue" in question
    ):
        region_revenue = df.groupby("region")["revenue"].sum()
        best_region = region_revenue.idxmax()
        revenue = region_revenue.max()

        return (
            f"{best_region} generated the most revenue "
            f"with ${revenue:,.2f}."
        )

    if "region" in question and (
        "most profit" in question
        or "highest profit" in question
    ):
        region_profit = df.groupby("region")["profit"].sum()
        best_region = region_profit.idxmax()
        profit = region_profit.max()

        return (
            f"{best_region} generated the most profit "
            f"with ${profit:,.2f}."
        )

    # -------------------------
    # BEST SALESPERSON
    # -------------------------

    if "salesperson" in question and (
        "most profit" in question
        or "highest profit" in question
    ):
        salesperson_profit = df.groupby("salesperson")["profit"].sum()
        best_salesperson = salesperson_profit.idxmax()
        profit = salesperson_profit.max()

        return (
            f"{best_salesperson} generated the most profit "
            f"with ${profit:,.2f}."
        )

    if "salesperson" in question and (
        "most revenue" in question
        or "highest revenue" in question
    ):
        salesperson_revenue = df.groupby("salesperson")["revenue"].sum()
        best_salesperson = salesperson_revenue.idxmax()
        revenue = salesperson_revenue.max()

        return (
            f"{best_salesperson} generated the most revenue "
            f"with ${revenue:,.2f}."
        )

    # -------------------------
    # TOP 5 PRODUCTS
    # -------------------------

    if "top 5" in question and "product" in question:
        top_products = (
            df.groupby("product")["revenue"]
            .sum()
            .sort_values(ascending=False)
            .head(5)
        )

        result = "Top 5 products by revenue:\n"

        for product, revenue in top_products.items():
            result += f"- {product}: ${revenue:,.2f}\n"

        return result

    # -------------------------
    # CUSTOMER COUNT
    # -------------------------

    if "customers" in question and (
        "how many" in question
        or "number of" in question
        or "total" in question
    ):
        customer_count = df["customer"].nunique()

        return f"There are {customer_count:,} unique customers."

    # -------------------------
    # SALES COUNT
    # -------------------------

    if "sales" in question and (
        "how many" in question
        or "number of" in question
        or "total" in question
    ):
        return f"There are {len(df):,} total sales transactions."

    # -------------------------
    # FALLBACK
    # -------------------------

    return (
        "I can currently analyze total revenue, total profit, "
        "total units sold, average revenue, average profit, "
        "average discount, top products, top regions, "
        "top salespeople, customers, and sales transactions."
    )