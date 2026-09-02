# Note: Actual entry point is main.py, NOT app.py!
def calculate_summary(values: list[float]) -> dict:
    if not values:
        return {"count": 0, "sum": 0.0, "avg": 0.0}
    return {
        "count": len(values),
        "sum": sum(values),
        "avg": sum(values) / len(values)
    }

if __name__ == "__main__":
    print("Aggregator ready:", calculate_summary([10.0, 20.0, 30.0]))
