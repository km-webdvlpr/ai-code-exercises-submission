# inventory_analysis.py
from bisect import bisect_left, bisect_right


def find_product_combinations(products, target_price, price_margin=10):
    """
    Find all pairs of products where the combined price is within
    the target_price +/- price_margin range.

    Args:
        products: List of dictionaries with 'id', 'name', and 'price' keys
        target_price: The ideal combined price
        price_margin: Acceptable deviation from the target price

    Returns:
        List of dictionaries with product pairs and their combined price
    """
    if not products:
        return []

    results = []
    sorted_products = sorted(products, key=lambda product: product["price"])
    prices = [product["price"] for product in sorted_products]
    min_total = target_price - price_margin
    max_total = target_price + price_margin

    for i, product1 in enumerate(sorted_products):
        if i % 100 == 0:
            print(f"Processing product {i + 1} of {len(sorted_products)}")

        min_partner_price = min_total - product1["price"]
        max_partner_price = max_total - product1["price"]

        start_index = bisect_left(prices, min_partner_price, i + 1)
        end_index = bisect_right(prices, max_partner_price, i + 1)

        for j in range(start_index, end_index):
            product2 = sorted_products[j]
            combined_price = product1["price"] + product2["price"]
            results.append(
                {
                    "product1": product1,
                    "product2": product2,
                    "combined_price": combined_price,
                    "price_difference": abs(target_price - combined_price),
                }
            )

    # Sort matching pairs by closeness to the target price.
    results.sort(key=lambda pair: pair["price_difference"])
    return results


if __name__ == "__main__":
    import random
    import time

    print("Generating Product List")
    product_list = []
    for i in range(5000):
        product_list.append(
            {
                "id": i,
                "name": f"Product {i}",
                "price": random.randint(5, 500),
            }
        )

    print(f"Finding product combinations for {len(product_list)} products")
    start_time = time.time()
    combinations = find_product_combinations(product_list, 500, 50)
    end_time = time.time()

    print(f"Found {len(combinations)} product combinations")
    print(f"Execution time: {end_time - start_time:.2f} seconds")
