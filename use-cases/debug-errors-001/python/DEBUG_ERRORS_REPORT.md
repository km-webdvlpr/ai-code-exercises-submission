# Error Diagnosis Challenge Report

## What I Worked On

I completed the Python version of the debugging exercise in:

- `stock_manager.py`
- `image_processor.py`

## Issue 1: `stock_manager.py`

### Problem

The inventory report crashed with:

```text
IndexError: list index out of range
```

### Root Cause

The loop used:

```python
for i in range(len(items) + 1)
```

That extra `+ 1` made the code try to read one item past the end of the list.

### Fix

I changed it to:

```python
for i in range(len(items))
```

### Verification

I ran:

```bash
python -m unittest discover tests -v
```

Result:
- all 2 stock manager tests passed

## Issue 2: `image_processor.py`

### Problem

The file created a huge artificial nested list and converted it into a NumPy array for every image. That design could easily cause an out-of-memory failure.

### Root Cause

The code was not actually processing the image contents. It was generating a very large 5000 x 5000 x 64 data structure in memory for each file.

### Fix

I replaced that with a lighter real image-processing flow:

- open the image
- convert it to RGB
- downscale it with `thumbnail((1024, 1024))`
- convert it into a `float32` NumPy array

### Why This Fix Makes Sense

This keeps the same general output idea, which is "processed image data as a NumPy array," but removes the fake oversized allocation that caused the memory issue.

### Verification

I ran:

```bash
python image_processor.py
```

Result:
- the sample images processed successfully
- output confirmed 2 images were processed

## What I Learned

My main lesson from this exercise is that debugging is not just about fixing the crash message. I also need to look for the real design problem behind the failure.

- the stock manager bug was a simple off-by-one bug
- the image processor bug was a resource-usage design problem

## Final Summary

I fixed both confirmed issues in the Python debugging exercise and verified the results by running the stock manager tests and the image processor script successfully.
