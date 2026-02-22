# datacurve-test-fixture

End-to-end test fixture for the [datacurve](../datacurve) app.

## Purpose

This repo provides a self-contained target for datacurve's `/run` endpoint. It contains a known bug on `main` and a fix on a feature branch, so the datacurve pipeline can clone the PR branch, run `pytest tests/`, and verify pass/fail behavior end-to-end.

## The Bug

`math_utils.py` contains a `sum_evens()` function with a wrong modulo check:

```python
# BUG: n % 2 == 1 filters odd numbers, not even
return sum(n for n in numbers if n % 2 == 1)
```

Calling `sum_evens([1, 2, 3, 4])` returns `4` (sum of odds) instead of `6` (sum of evens).

## Branch Structure

| Branch | State |
|--------|-------|
| `main` | Buggy — `test_sum_evens_basic` and `test_sum_evens_negative` fail |
| `fix/sum-evens-modulo-check` | Fixed — all 4 tests pass |

## Running Tests Locally

```bash
pip install -r requirements.txt
pytest tests/
```

## task.json

`task.json` describes the bug for the datacurve pipeline. Update the `repo_url` and `base_commit` placeholders after pushing to GitHub.
