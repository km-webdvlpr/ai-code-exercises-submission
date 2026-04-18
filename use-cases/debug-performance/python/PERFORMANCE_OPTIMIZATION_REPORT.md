# Performance Optimization Challenge Report

## What I Worked On

I completed the Python performance exercise by optimizing:

- `inventory_analysis.py`

## Original Performance Problem

The original `find_product_combinations()` function used a brute-force approach:

- loop through every product
- compare it with every other product
- scan the existing results to avoid duplicate pairs

That means the work grew very quickly as the product list got larger.

## Root Cause I Identified

The main bottlenecks were:

1. a full nested comparison across the whole product list
2. duplicate detection using `any(...)` over the growing results list

So the function was doing more work than necessary both while searching and while de-duplicating.

## What I Changed

I changed the algorithm to:

1. sort products by price once
2. build a list of prices
3. use `bisect_left` and `bisect_right` to find only the partner-price range that can possibly match the target
4. iterate only over that candidate slice
5. only consider partners after the current item, which removes duplicate reversed pairs naturally

## Why The New Approach Is Better

The new version avoids checking obviously impossible pairs and does not need to scan the full results list to remove duplicates.

That means it scales much better as the inventory grows.

## Verification I Ran

### Correctness check

I ran a small deterministic sample and confirmed that the function returned the expected exact-price matches:

- `(1, 4, 350)`
- `(2, 3, 350)`

### Runtime check

I also ran a 1,000-product sample benchmark.

Confirmed result:

- about `96,361` matching combinations found
- completed in about `0.193s`
- this validation was manual rather than unit-test based

## What Is Confirmed vs Inferred

### Confirmed

- the new function returns matching pairs in the same result shape
- it still sorts results by `price_difference`
- it handles a 1,000-product sample quickly

### Inferred

- this approach should scale much better than the original brute-force version because it removes unnecessary comparisons and duplicate scans

## Final Summary

I optimized the Python inventory analysis exercise by replacing the brute-force pair search with a price-sorted search using binary search windows. The function keeps the same purpose and output shape, but now does far less unnecessary work.
