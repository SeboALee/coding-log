import csv
import math
import os
from datetime import datetime

import matplotlib.pyplot as plt
import yfinance as yf

TOTAL_AMOUNT = 12000
MONTHS = 12
CSV_FILE = "spy_monthly.csv"


def download_data(filename):
    data = yf.Ticker("SPY").history(period="max", interval="1mo", auto_adjust=True)
    data = data.iloc[:-1]

    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["Date", "Adjusted Close"])
        writer.writeheader()
        for date, row in data.iterrows():
            writer.writerow(
                {
                    "Date": date.strftime("%Y-%m-%d"),
                    "Adjusted Close": row["Close"],
                }
            )


def load_prices(filename):
    with open(filename) as file:
        reader = csv.DictReader(file)
        dates = []
        prices = []
        for row in reader:
            dates.append(row["Date"])
            prices.append(float(row["Adjusted Close"]))
    return dates, prices


def lump_sum_value(prices, start, amount, months):
    shares = amount / prices[start]
    end_price = prices[start + months]
    return shares * end_price


def monthly_value(prices, start, amount, months):
    monthly_amount = amount / months
    total_shares = 0
    for month in range(months):
        total_shares += monthly_amount / prices[start + month]
    return total_shares * prices[start + months]


def run_all_starts(dates, prices, amount, months):
    results = []
    for start in range(len(prices) - months):
        lump = lump_sum_value(prices, start, amount, months)
        monthly = monthly_value(prices, start, amount, months)
        if math.isclose(lump, monthly, abs_tol=0.01):
            winner = "tie"
        elif lump > monthly:
            winner = "lump"
        else:
            winner = "monthly"
        results.append(
            {
                "date": dates[start],
                "lump": lump,
                "monthly": monthly,
                "winner": winner,
            }
        )
    return results


def print_results(results):
    lump_wins = 0
    total_gap = 0

    for result in results:
        if result["winner"] == "lump":
            lump_wins += 1
        total_gap += result["lump"] - result["monthly"]

    percent = lump_wins / len(results) * 100
    average_gap = total_gap / len(results)

    print(f"Lump sum won {percent:.1f}% of the time")
    print(f"Average gap (lump minus monthly): ${average_gap:,.2f}")

    best_lump = results[0]
    worst_lump = results[0]
    best_monthly = results[0]
    worst_monthly = results[0]

    for result in results:
        if result["lump"] > best_lump["lump"]:
            best_lump = result
        if result["lump"] < worst_lump["lump"]:
            worst_lump = result
        if result["monthly"] > best_monthly["monthly"]:
            best_monthly = result
        if result["monthly"] < worst_monthly["monthly"]:
            worst_monthly = result

    print(f"Best lump sum start: {best_lump['date']} (${best_lump['lump']:,.2f})")
    print(f"Worst lump sum start: {worst_lump['date']} (${worst_lump['lump']:,.2f})")
    print(
        f"Best monthly start: {best_monthly['date']} (${best_monthly['monthly']:,.2f})"
    )
    print(
        f"Worst monthly start: {worst_monthly['date']} (${worst_monthly['monthly']:,.2f})"
    )


def make_chart(results):
    dates = []
    gaps = []

    for result in results:
        dates.append(datetime.strptime(result["date"], "%Y-%m-%d"))
        gaps.append(result["lump"] - result["monthly"])

    plt.figure(figsize=(12, 6))
    plt.plot(dates, gaps, label="Lump Sum - Monthly", color="blue")
    plt.axhline(0, color="black", linestyle="solid", linewidth=2)
    plt.xlabel("Start month")
    plt.ylabel("Lump sum minus monthly ($)")
    plt.title("Lump Sum vs. Monthly Investing")
    plt.legend()
    plt.savefig("chart.png")


def make_values_chart(results):
    dates = []
    lump_values = []
    monthly_values = []

    for result in results:
        dates.append(datetime.strptime(result["date"], "%Y-%m-%d"))
        lump_values.append(result["lump"])
        monthly_values.append(result["monthly"])

    plt.figure(figsize=(12, 6))
    plt.plot(dates, lump_values, label="Lump sum", color="blue")
    plt.plot(dates, monthly_values, label="Monthly", color="orange")
    plt.axhline(TOTAL_AMOUNT, color="black", linestyle="dashed", linewidth=1)
    plt.xlabel("Start month")
    plt.ylabel("Value 12 months after the start ($)")
    plt.title("Final value of each strategy")
    plt.legend()
    plt.savefig("chart_values.png")


def make_wins_chart(results):
    lump_wins = 0
    monthly_wins = 0
    ties = 0

    for result in results:
        if result["winner"] == "lump":
            lump_wins += 1
        elif result["winner"] == "monthly":
            monthly_wins += 1
        else:
            ties += 1

    plt.figure(figsize=(6, 6))
    plt.bar(
        ["Lump sum", "Monthly", "Tie"],
        [lump_wins, monthly_wins, ties],
        color=["blue", "orange", "gray"],
    )
    plt.ylabel("Number of start months won")
    plt.title("How often each strategy won")
    plt.savefig("chart_wins.png")


def main():
    if not os.path.exists(CSV_FILE):
        download_data(CSV_FILE)

    dates, prices = load_prices(CSV_FILE)
    results = run_all_starts(dates, prices, TOTAL_AMOUNT, MONTHS)
    print_results(results)
    make_chart(results)
    make_values_chart(results)
    make_wins_chart(results)
    plt.show()


if __name__ == "__main__":
    main()
