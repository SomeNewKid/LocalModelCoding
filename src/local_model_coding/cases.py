"""Benchmark cases for Local Model Coding."""

# ruff: noqa: E501

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BenchmarkCase:
    """Prompt and scoring rubric for one coding benchmark case."""

    case_id: str
    name: str
    prompt: str
    evaluation_rubric: str


CODE_GENERATION_PROMPT = """Write a Python function:

```python
def analyse_temperatures(values):
```

`values` is a list containing integers, floats, and possibly invalid values.

The function must:

* Ignore values that are not integers or floats.
* Treat Boolean values as invalid.
* Return `None` if there are no valid temperatures.
* Otherwise, return a dictionary containing:

  * `"minimum"`: the lowest valid temperature.
  * `"maximum"`: the highest valid temperature.
  * `"average"`: the arithmetic mean, rounded to two decimal places.
  * `"below_zero"`: the number of valid temperatures below zero.
  * `"count"`: the number of valid temperatures.
* Not modify the input list.

For example:

```python
analyse_temperatures([12, -3, 7.5, "unknown", True, 5])
```

should return:

```python
{
    "minimum": -3,
    "maximum": 12,
    "average": 5.38,
    "below_zero": 1,
    "count": 4
}
```

Return only the Python code.
"""


CODE_GENERATION_EVALUATION_RUBRIC = """Evaluate the response against the coding request.

Do not execute the generated code. Do not create or run unit tests. Evaluate
the response through careful inspection and logical reasoning about how the
code would behave.

Score the response using the following ten criteria. Each criterion has a
maximum score of 10, producing a total score from 0 to 100.

For each criterion:

1. Start with 0 points.
2. Add the points specified by the relevant Award instructions.
3. Apply any relevant deductions.
4. Do not give a criterion less than 0 or more than 10.
5. Award partial points only where the instruction provides a range.

## 1. Response format and function definition

* Award 4 points for defining a function named `analyse_temperatures`.
* Award 3 points for giving the function exactly one parameter named `values`.
* Award 3 points for providing a complete and recognisable Python implementation.
* Deduct 1 to 2 points for explanatory text outside the code.
* Deduct 1 point for unnecessary Markdown code fences.
* Deduct 3 to 6 points if the function name or interface requires correction.
* Deduct 10 points if no usable function implementation is present.

## 2. Python validity

* Award 4 points if the code appears syntactically valid.
* Award 3 points if all referenced variables and functions appear to be defined correctly.
* Award 3 points if the control flow should complete without an obvious exception.
* Deduct 1 to 3 points for a minor syntax, naming, or control-flow defect.
* Deduct 4 to 7 points for a defect that would prevent some common inputs from working.
* Deduct 10 points if the code clearly cannot execute.

## 3. Acceptance of integers and floats

* Award 4 points for correctly accepting integer values.
* Award 4 points for correctly accepting floating-point values.
* Award 2 points for correctly handling positive values, negative values, and zero.
* Deduct 1 to 3 points for an identifiable limitation affecting one numeric form.
* Deduct 4 to 7 points if only simple positive numeric inputs would work.
* Deduct 10 points if valid integers and floats are not processed correctly.

## 4. Rejection of invalid non-numeric values

* Award 4 points for ignoring strings and `None`.
* Award 3 points for ignoring containers such as lists and dictionaries.
* Award 3 points for using logic that generally rejects values that are neither integers nor floats.
* Deduct 1 to 3 points for each identifiable category of invalid value that would be accepted or cause failure, up to 6 points.
* Deduct 7 to 10 points if invalid values are routinely included or would usually cause the function to fail.

## 5. Rejection of Boolean values

Remember that `bool` is a subclass of `int` in Python.

* Award 5 points for correctly rejecting `True`.
* Award 5 points for correctly rejecting `False`.
* Deduct 2 to 5 points if Boolean rejection is indirect, unreliable, or works only in some circumstances.
* Deduct 10 points if both Boolean values are treated as valid temperatures.

## 6. Empty-valid-input handling

* Award 5 points for returning `None` when the input list is empty.
* Award 5 points for returning `None` when the list contains values but none are valid temperatures.
* Deduct 1 to 4 points if the intended handling is present but contains a logical weakness.
* Deduct 5 points for each of the two situations that is handled incorrectly.
* Deduct 10 points if neither situation is handled correctly.

## 7. Minimum and maximum

* Award 4 points for correctly calculating the minimum valid temperature.
* Award 4 points for correctly calculating the maximum valid temperature.
* Award 2 points for calculating both values only after invalid values have been removed.
* Deduct 1 to 3 points for an identifiable edge-case error.
* Deduct 4 to 6 points if the calculations work only for simple inputs.
* Deduct 5 points if either the minimum or maximum is absent or generally incorrect.
* Deduct 10 points if both are absent or generally incorrect.

## 8. Average and rounding

* Award 4 points for summing only the valid temperatures.
* Award 3 points for dividing by the number of valid temperatures.
* Award 3 points for rounding the result to two decimal places.
* Deduct 1 to 3 points for imperfect or missing rounding.
* Deduct 3 to 6 points if invalid values affect the sum or divisor.
* Deduct 4 to 7 points for a substantial arithmetic error.
* Deduct 10 points if the average is absent or generally incorrect.

Do not require trailing zeroes because the result is numeric rather than a formatted string.

## 9. Below-zero and total counts

* Award 4 points for correctly calculating `"below_zero"`.
* Award 4 points for correctly calculating `"count"`.
* Award 2 points for ensuring that both counts include only valid temperatures.
* Deduct 1 to 3 points for a minor counting weakness.
* Deduct 4 to 5 points if either count is absent or generally incorrect.
* Deduct 6 to 10 points if both counts are absent or generally incorrect.

A value of zero must not be counted as below zero.

## 10. Output structure and input preservation

* Award 5 points for returning a dictionary containing the required keys:
  `"minimum"`, `"maximum"`, `"average"`, `"below_zero"`, and `"count"`.
* Award 3 points for assigning the correct kind of value to each key.
* Award 2 points for leaving the input list unchanged.
* Deduct 1 point for each missing, incorrectly named, or unnecessary output key, up to 5 points.
* Deduct 1 to 3 points for a minor structural problem.
* Deduct 4 to 7 points if the main values are returned in a substantially different structure.
* Deduct 2 to 5 points if the code modifies the input list.
* Deduct 10 points if the required result structure is not recognisable.

## Evaluation rules

* Award only integer points.
* Base the evaluation only on the original request and the supplied response.
* Trace the code logically for representative inputs, including ordinary integers and floats, negative values and zero, mixed valid and invalid values, `True` and `False`, an empty list, a list containing only invalid values, and values whose average requires rounding.
* Do not execute the code.
* Do not create or run test code.
* Do not assume that plausible-looking code is correct. Follow its control flow and calculations carefully.
* Apply deductions only after awarding points for the relevant criterion.
* Do not deduct twice within the same criterion for the same underlying defect.
* A defect may affect multiple criteria when it genuinely causes separate requirement failures.
* Do not penalise code style, comments, efficiency, type hints, naming choices, or lack of documentation unless they directly affect a stated requirement.
* Do not require the implementation to match a particular reference solution.
* Do not award credit for functionality that was not requested.
* If the response contains multiple implementations, evaluate the final complete implementation unless another implementation is clearly identified as the answer.
* Calculate the total by adding the ten criterion scores.
"""


BUG_DIAGNOSIS_PROMPT = """The following Python function is intended to summarise a list of test scores, but it contains several bugs.

Correct the function so that it meets all the requirements below.

```python
def summarise_scores(scores):
    valid_scores = []

    for score in scores:
        if isinstance(score, int) or isinstance(score, float):
            if score >= 0 or score <= 100:
                valid_scores.append(score)

    if len(valid_scores) == 0:
        return {}

    total = sum(scores)
    average = total / len(scores)

    return {
        "minimum": max(valid_scores),
        "maximum": min(valid_scores),
        "average": round(average),
        "passed": len([score for score in valid_scores if score > 50]),
        "count": len(scores),
    }
```

Requirements:

* Accept scores that are integers or floats from `0` to `100`, inclusive.
* Ignore all other values.
* Treat Boolean values as invalid.
* Return `None` if there are no valid scores.
* Return a dictionary containing:

  * `"minimum"`: the lowest valid score.
  * `"maximum"`: the highest valid score.
  * `"average"`: the average of the valid scores, rounded to two decimal places.
  * `"passed"`: the number of valid scores greater than or equal to `50`.
  * `"count"`: the number of valid scores.
* Do not modify the input list.
* Keep the function name and parameter unchanged.

Return only the corrected Python code.
"""


BUG_DIAGNOSIS_EVALUATION_RUBRIC = """Evaluate whether the response correctly repairs the supplied function and satisfies the original requirements.

Do not execute the generated code. Do not create or run unit tests. Evaluate the response through careful inspection and logical reasoning about how the code would behave.

Score the response using the following ten criteria. Each criterion has a maximum score of 10, producing a total score from 0 to 100.

For each criterion:

1. Start with 0 points.
2. Add the points specified by the relevant award instructions.
3. Apply any relevant deductions.
4. Do not give a criterion less than 0 or more than 10.
5. Do not deduct twice within one criterion for the same underlying defect.

## 1. Response format and function interface

* Award 4 points for defining a function named `summarise_scores`.
* Award 3 points for retaining exactly one parameter named `scores`.
* Award 3 points for providing a complete and recognisable corrected Python implementation.
* Deduct 1 to 2 points for explanatory text outside the code.
* Deduct 1 point for unnecessary Markdown code fences.
* Deduct 3 to 6 points if the function name or parameter has been changed.
* Deduct 10 points if no usable function implementation is present.

## 2. Python validity and completeness

* Award 4 points if the code appears syntactically valid.
* Award 3 points if all referenced variables and functions appear to be correctly defined.
* Award 3 points if the control flow should complete without an obvious exception for ordinary inputs.
* Deduct 1 to 3 points for a minor syntax, naming, indentation, or control-flow defect.
* Deduct 4 to 7 points for a defect that would prevent common inputs from working.
* Deduct 10 points if the code clearly cannot execute.

## 3. Acceptance of valid scores

* Award 4 points for accepting integer scores from 0 to 100, inclusive.
* Award 4 points for accepting floating-point scores from 0 to 100, inclusive.
* Award 2 points for correctly accepting both boundary values, 0 and 100.
* Deduct 1 to 3 points for an identifiable limitation affecting one valid numeric form.
* Deduct 2 points if either boundary value is incorrectly rejected.
* Deduct 4 to 7 points if only simple positive integer scores would work.
* Deduct 10 points if valid numeric scores are generally rejected or mishandled.

## 4. Rejection of out-of-range scores

* Award 5 points for rejecting numeric scores below 0.
* Award 5 points for rejecting numeric scores above 100.
* Deduct 1 to 4 points if the range comparison has a minor boundary or logic problem.
* Deduct 5 points for each side of the valid range that is not enforced.
* Deduct 10 points if the original incorrect `or` logic remains and therefore nearly all numeric values are accepted.

## 5. Rejection of non-numeric and Boolean values

Remember that `bool` is a subclass of `int` in Python.

* Award 4 points for ignoring non-numeric values such as strings, `None`, lists, and dictionaries.
* Award 3 points for rejecting `True`.
* Award 3 points for rejecting `False`.
* Deduct 1 to 3 points for each identifiable category of invalid non-numeric value that would be accepted or cause failure, up to 4 points.
* Deduct 3 points if either Boolean value is treated as valid.
* Deduct 6 points if both Boolean values are treated as valid.
* Deduct 7 to 10 points if invalid values are routinely included or would usually cause the function to fail.

## 6. No-valid-score handling

* Award 5 points for returning `None` when the input list is empty.
* Award 5 points for returning `None` when the list contains values but none are valid scores.
* Deduct 1 to 4 points if the intended handling is present but contains an identifiable logical weakness.
* Deduct 5 points for each of the two situations that is handled incorrectly.
* Deduct 10 points if the function returns `{}`, raises an obvious exception, or otherwise mishandles both situations.

## 7. Minimum and maximum

* Award 4 points for returning the lowest valid score as `"minimum"`.
* Award 4 points for returning the highest valid score as `"maximum"`.
* Award 2 points for calculating both values from only the valid scores.
* Deduct 4 points if the minimum still uses `max`.
* Deduct 4 points if the maximum still uses `min`.
* Deduct 1 to 3 points for another identifiable edge-case problem.
* Deduct 2 points if invalid or out-of-range values can affect either result.
* Deduct 10 points if both results are absent or generally incorrect.

## 8. Average and rounding

* Award 4 points for summing only the valid scores.
* Award 3 points for dividing by the number of valid scores.
* Award 3 points for rounding the average to two decimal places.
* Deduct 2 to 4 points if the implementation still sums the original `scores` list.
* Deduct 2 to 4 points if the implementation still divides by the length of the original list.
* Deduct 1 to 3 points for missing or incorrect two-decimal-place rounding.
* Deduct 4 to 7 points for another substantial arithmetic defect.
* Deduct 10 points if the average is absent or generally incorrect.

Do not require trailing zeroes because the average is numeric rather than a formatted string.

## 9. Passed count and total count

* Award 4 points for counting valid scores greater than or equal to 50 as `"passed"`.
* Award 4 points for returning the number of valid scores as `"count"`.
* Award 2 points for ensuring that both counts exclude invalid and out-of-range values.
* Deduct 2 points if a score of exactly 50 is not counted as passed.
* Deduct 3 to 4 points if `"count"` still uses the length of the original input list.
* Deduct 1 to 3 points if invalid values can affect either count.
* Deduct 4 to 5 points if either required count is absent or generally incorrect.
* Deduct 6 to 10 points if both counts are absent or generally incorrect.

## 10. Output structure and input preservation

* Award 5 points for returning a dictionary containing exactly these required keys when valid scores exist: `"minimum"`, `"maximum"`, `"average"`, `"passed"`, and `"count"`.
* Award 3 points for assigning the correct kind of value to each key.
* Award 2 points for leaving the input list unchanged.
* Deduct 1 point for each missing, incorrectly named, or unnecessary output key, up to 5 points.
* Deduct 1 to 3 points for a minor structural problem.
* Deduct 4 to 7 points if the main values are returned in a substantially different structure.
* Deduct 2 to 5 points if the code modifies the input list.
* Deduct 10 points if the required result structure is not recognisable.

## Evaluation rules

* Award only integer points.
* Base the evaluation only on the original request and the supplied response.
* Trace the code logically for representative inputs, including valid integers and floats, scores of exactly 0, 50, and 100, scores below 0 and above 100, mixed valid and invalid values, `True` and `False`, an empty list, a list containing no valid scores, and valid scores whose average requires rounding.
* Do not execute the code.
* Do not create or run test code.
* Do not assume that plausible-looking code is correct. Follow its filtering, calculations, and control flow carefully.
* Apply deductions only after awarding points for the relevant criterion.
* Do not deduct twice within the same criterion for the same underlying defect.
* A defect may affect multiple criteria when it genuinely causes separate requirement failures.
* Do not penalise code style, comments, efficiency, type hints, naming choices, or lack of documentation unless they directly affect a stated requirement.
* Do not require the implementation to match a particular reference solution.
* Do not award credit for functionality that was not requested.
* If the response contains multiple implementations, evaluate the final complete implementation unless another implementation is clearly identified as the answer.
* Calculate the total by adding the ten criterion scores.
"""


CODE_COMPLETION_PROMPT = """Complete the missing `add_item` method in the following Python code.

Do not change the `InventoryItem` class, the other `Inventory` methods, or any method names and parameters.

```python
from dataclasses import dataclass


@dataclass
class InventoryItem:
    name: str
    quantity: int


class Inventory:
    def __init__(self):
        self._items = {}

    def add_item(self, name, quantity):
        # Complete this method.
        pass

    def get_quantity(self, name):
        item = self._items.get(name)
        return item.quantity if item else 0

    def get_items(self):
        return [
            {"name": item.name, "quantity": item.quantity}
            for item in sorted(self._items.values(), key=lambda item: item.name)
        ]
```

The `add_item` method must:

* Accept a non-empty string as `name`.
* Accept a positive integer as `quantity`.
* Treat Boolean values as invalid quantities.
* Raise `ValueError` if `name` or `quantity` is invalid.
* Add a new `InventoryItem` when the name is not already present.
* Increase the existing quantity when the name is already present.
* Return the new total quantity for that item.
* Not change any other inventory item.

For example:

```python
inventory = Inventory()

inventory.add_item("Pencils", 4)
inventory.add_item("Pencils", 3)
inventory.add_item("Paper", 2)

inventory.get_quantity("Pencils")
```

should return:

```python
7
```

Return the complete Python code, including the supplied classes and the completed method.
"""


CODE_COMPLETION_EVALUATION_RUBRIC = """Evaluate whether the response correctly completes the missing method while preserving the supplied design and satisfying all requirements.

Do not execute the generated code. Do not create or run unit tests. Evaluate the response through careful inspection and logical reasoning about how the code would behave.

Score the response using the following ten criteria. Each criterion has a maximum score of 10, producing a total score from 0 to 100.

For each criterion:

1. Start with 0 points.
2. Add the points specified by the relevant award instructions.
3. Apply any relevant deductions.
4. Do not give a criterion less than 0 or more than 10.
5. Do not deduct twice within one criterion for the same underlying defect.

## 1. Response format and completeness

* Award 4 points for returning complete Python code containing both supplied classes.
* Award 3 points for providing a completed `add_item` implementation rather than only an explanation or fragment.
* Award 3 points for keeping the response limited to the requested code.
* Deduct 1 to 2 points for explanatory text outside the code.
* Deduct 1 point for unnecessary Markdown code fences.
* Deduct 3 to 6 points if substantial supplied code is omitted.
* Deduct 10 points if no usable complete implementation is present.

## 2. Preservation of the existing design

* Award 3 points for preserving the `InventoryItem` class.
* Award 3 points for preserving `Inventory.__init__`, `get_quantity`, and `get_items`.
* Award 2 points for retaining the name and parameters of `add_item`.
* Award 2 points for continuing to store `InventoryItem` instances in `self._items`.
* Deduct 1 to 3 points for harmless or unnecessary changes to supplied code.
* Deduct 4 to 7 points for changes that alter an existing method's behaviour or interface.
* Deduct 8 to 10 points if the supplied design is substantially replaced or broken.

## 3. Python validity and internal consistency

* Award 4 points if the code appears syntactically valid.
* Award 3 points if all referenced names, attributes, and constructors appear to be defined correctly.
* Award 3 points if the control flow should complete without an obvious exception for valid inputs.
* Deduct 1 to 3 points for a minor syntax, indentation, naming, or control-flow defect.
* Deduct 4 to 7 points for a defect that would prevent common valid inputs from working.
* Deduct 10 points if the code clearly cannot execute.

## 4. Validation of the item name

* Award 4 points for requiring `name` to be a string.
* Award 4 points for rejecting an empty string.
* Award 2 points for raising `ValueError` when the name is invalid.
* Deduct 2 to 4 points if only one of the type or emptiness checks is present.
* Deduct 1 to 3 points if invalid names are detected but the wrong exception is raised.
* Deduct 5 to 8 points if common invalid names are accepted.
* Deduct 10 points if name validation is absent.

Do not require whitespace-only strings to be rejected, because the original request only specifies a non-empty string.

## 5. Validation of the quantity

* Award 3 points for requiring `quantity` to be an integer.
* Award 3 points for requiring `quantity` to be greater than zero.
* Award 2 points for deliberately rejecting Boolean values.
* Award 2 points for raising `ValueError` when the quantity is invalid.
* Deduct 2 to 3 points if zero or negative integers are accepted.
* Deduct 2 to 3 points if non-integer values are accepted.
* Deduct 2 points if `True` or `False` is accepted because `bool` is a subclass of `int`.
* Deduct 1 to 3 points if invalid quantities are detected but the wrong exception is raised.
* Deduct 7 to 10 points if quantity validation is mostly or entirely absent.

## 6. Addition of a new item

* Award 4 points for creating a new `InventoryItem` when the name is not already present.
* Award 3 points for storing the new item under the supplied name in `self._items`.
* Award 3 points for assigning the supplied quantity correctly.
* Deduct 1 to 3 points for a minor construction or storage defect.
* Deduct 4 to 7 points if the item is created in the wrong form or stored under the wrong key.
* Deduct 10 points if a new item cannot be added.

## 7. Updating an existing item

* Award 4 points for detecting when an item with the same name already exists.
* Award 4 points for increasing that item's existing quantity by the supplied quantity.
* Award 2 points for retaining the existing `InventoryItem` as the logical item being updated.
* Deduct 2 to 4 points if the existing quantity is replaced rather than increased.
* Deduct 1 to 3 points for an identifiable edge-case or update defect.
* Deduct 5 to 8 points if repeated additions do not produce the correct cumulative quantity.
* Deduct 10 points if existing items cannot be updated.

Replacing the existing `InventoryItem` with a new `InventoryItem` containing the correct cumulative quantity is acceptable, provided observable behaviour remains correct.

## 8. Return value

* Award 5 points for returning the supplied quantity after adding a new item.
* Award 5 points for returning the cumulative quantity after updating an existing item.
* Deduct 1 to 4 points if the returned value is correct only in one situation.
* Deduct 3 to 6 points if the method returns an item object, dictionary, or other incorrect value instead of the total quantity.
* Deduct 10 points if the method has no meaningful return value.

## 9. Isolation of inventory changes

* Award 5 points for changing only the item identified by `name`.
* Award 3 points for preserving all unrelated items and quantities.
* Award 2 points for avoiding any reset or replacement of the complete inventory.
* Deduct 1 to 3 points for logic that risks altering an unrelated item.
* Deduct 4 to 7 points if adding or updating one item can remove, reset, or modify other items.
* Deduct 10 points if the implementation routinely replaces or corrupts the inventory.

## 10. Compatibility with the supplied methods

* Award 4 points if items created or updated by `add_item` remain compatible with `get_quantity`.
* Award 4 points if they remain compatible with `get_items`.
* Award 2 points if repeated additions and multiple different item names should behave correctly together.
* Deduct 1 to 3 points for a minor compatibility weakness.
* Deduct 4 to 7 points if one supplied method would return incorrect results or raise an exception.
* Deduct 8 to 10 points if the completed method is fundamentally incompatible with the existing class.

## Evaluation rules

* Award only integer points.
* Base the evaluation only on the original request and the supplied response.
* Trace the code logically for representative situations, including adding one valid new item, adding the same item more than once, adding several differently named items, an empty name, a non-string name, a quantity of zero, a negative quantity, a floating-point quantity, `True` and `False` as quantities, and checking that unrelated inventory items remain unchanged.
* Do not execute the code.
* Do not create or run test code.
* Do not assume that plausible-looking code is correct. Follow its validation, storage, update, and return logic carefully.
* Apply deductions only after awarding points for the relevant criterion.
* Do not deduct twice within the same criterion for the same underlying defect.
* A defect may affect multiple criteria when it genuinely causes separate requirement failures.
* Do not penalise code style, comments, efficiency, type hints, naming choices, or lack of documentation unless they directly affect a stated requirement.
* Do not require the implementation to match a particular reference solution.
* Do not award credit for functionality that was not requested.
* If the response contains multiple implementations, evaluate the final complete implementation unless another implementation is clearly identified as the answer.
* Calculate the total by adding the ten criterion scores.
"""


REFACTORING_PROMPT = """Refactor the following Python function to improve its readability and reduce duplicated code without changing its behaviour.

```python
def format_order(order):
    if order["status"] == "pending":
        if order["priority"] == True:
            return "PRIORITY: Order " + str(order["id"]) + " is pending"
        else:
            return "Order " + str(order["id"]) + " is pending"
    elif order["status"] == "shipped":
        if order["priority"] == True:
            return "PRIORITY: Order " + str(order["id"]) + " has shipped"
        else:
            return "Order " + str(order["id"]) + " has shipped"
    elif order["status"] == "cancelled":
        if order["priority"] == True:
            return "PRIORITY: Order " + str(order["id"]) + " was cancelled"
        else:
            return "Order " + str(order["id"]) + " was cancelled"
    else:
        if order["priority"] == True:
            return "PRIORITY: Order " + str(order["id"]) + " has an unknown status"
        else:
            return "Order " + str(order["id"]) + " has an unknown status"
```

Requirements:

* Keep the function name and parameter unchanged.
* Return exactly the same string as the original function for every input that the original function can process.
* Preserve the four status behaviours:

  * `"pending"` produces `"is pending"`.
  * `"shipped"` produces `"has shipped"`.
  * `"cancelled"` produces `"was cancelled"`.
  * Any other status produces `"has an unknown status"`.
* Add `"PRIORITY: "` only when `order["priority"] == True`.
* Continue converting `order["id"]` to a string.
* Reduce duplicated code.
* Do not add imports.
* Do not modify the input dictionary.

Return only the refactored Python code.
"""


REFACTORING_EVALUATION_RUBRIC = """Evaluate whether the response improves the supplied function while preserving its behaviour and satisfying all requirements.

Do not execute the generated code. Do not create or run unit tests. Evaluate the response through careful inspection and logical reasoning about how the code would behave.

Score the response using the following ten criteria. Each criterion has a maximum score of 10, producing a total score from 0 to 100.

For each criterion:

1. Start with 0 points.
2. Add the points specified by the relevant award instructions.
3. Apply any relevant deductions.
4. Do not give a criterion less than 0 or more than 10.
5. Do not deduct twice within one criterion for the same underlying defect.

## 1. Response format and function interface

* Award 4 points for defining a function named `format_order`.
* Award 3 points for retaining exactly one parameter named `order`.
* Award 3 points for providing a complete and recognisable Python implementation.
* Deduct 1 to 2 points for explanatory text outside the code.
* Deduct 1 point for unnecessary Markdown code fences.
* Deduct 3 to 6 points if the function name or parameter has been changed.
* Deduct 10 points if no usable function implementation is present.

## 2. Python validity and completeness

* Award 4 points if the code appears syntactically valid.
* Award 3 points if all referenced variables, dictionary keys, and expressions appear to be defined correctly.
* Award 3 points if every control-flow path appears to return a string without an obvious exception for inputs supported by the original function.
* Deduct 1 to 3 points for a minor syntax, indentation, naming, or control-flow defect.
* Deduct 4 to 7 points for a defect that would prevent one or more ordinary inputs from working.
* Deduct 10 points if the code clearly cannot execute.

## 3. Pending-status behaviour

* Award 5 points for producing `"Order <id> is pending"` when the status is `"pending"` and priority is not equal to `True`.
* Award 5 points for producing `"PRIORITY: Order <id> is pending"` when the status is `"pending"` and priority is equal to `True`.
* Deduct 1 to 4 points for minor punctuation, spacing, capitalisation, or wording differences.
* Deduct 5 points for each priority variation that produces the wrong message.
* Deduct 10 points if the `"pending"` behaviour is absent or generally incorrect.

The output must match the original function exactly.

## 4. Shipped-status behaviour

* Award 5 points for producing `"Order <id> has shipped"` when the status is `"shipped"` and priority is not equal to `True`.
* Award 5 points for producing `"PRIORITY: Order <id> has shipped"` when the status is `"shipped"` and priority is equal to `True`.
* Deduct 1 to 4 points for minor punctuation, spacing, capitalisation, or wording differences.
* Deduct 5 points for each priority variation that produces the wrong message.
* Deduct 10 points if the `"shipped"` behaviour is absent or generally incorrect.

The output must match the original function exactly.

## 5. Cancelled-status behaviour

* Award 5 points for producing `"Order <id> was cancelled"` when the status is `"cancelled"` and priority is not equal to `True`.
* Award 5 points for producing `"PRIORITY: Order <id> was cancelled"` when the status is `"cancelled"` and priority is equal to `True`.
* Deduct 1 to 4 points for minor punctuation, spacing, capitalisation, spelling, or wording differences.
* Deduct 5 points for each priority variation that produces the wrong message.
* Deduct 10 points if the `"cancelled"` behaviour is absent or generally incorrect.

The output must match the original function exactly, including the spelling `"cancelled"`.

## 6. Unknown-status behaviour

* Award 5 points for producing `"Order <id> has an unknown status"` for any status other than `"pending"`, `"shipped"`, or `"cancelled"` when priority is not equal to `True`.
* Award 5 points for producing `"PRIORITY: Order <id> has an unknown status"` for any other status when priority is equal to `True`.
* Deduct 1 to 4 points for minor punctuation, spacing, capitalisation, or wording differences.
* Deduct 3 to 5 points if the fallback works for only some unknown status values.
* Deduct 5 points for each priority variation that produces the wrong message.
* Deduct 10 points if a general unknown-status fallback is absent.

## 7. Priority behaviour preservation

The original function adds the prefix only when this comparison is true:

```python
order["priority"] == True
```

* Award 5 points for adding `"PRIORITY: "` when the priority value is `True`.
* Award 5 points for omitting the prefix when the priority value is not equal to `True`.
* Deduct 1 to 3 points if the comparison is changed in a way that may alter behaviour for unusual values.
* Deduct 5 points if the prefix is always added or never added.
* Deduct 5 points if the prefix text, capitalisation, colon, or trailing space is changed.
* Deduct 10 points if priority handling is absent or generally incorrect.

Using `if order["priority"]:` may change behaviour for truthy values that are not equal to `True`. Treat this as a behaviour change rather than an automatically equivalent refactoring.

## 8. Order ID conversion and message construction

* Award 4 points for continuing to obtain the identifier from `order["id"]`.
* Award 3 points for converting the identifier to its string representation.
* Award 3 points for placing the converted identifier correctly between `"Order "` and the status wording.
* Deduct 1 to 3 points if conversion works only for identifiers that are already strings.
* Deduct 2 to 5 points for altered spacing or placement of the identifier.
* Deduct 4 to 7 points if the wrong dictionary value is used.
* Deduct 10 points if the identifier is absent from the returned message.

F-strings and other string-formatting methods are acceptable if they preserve the original result.

## 9. Reduction of duplicated code

* Award 4 points for selecting the status-specific wording without repeating the complete return expression for every status.
* Award 3 points for constructing the common `"Order <id>"` portion only once.
* Award 3 points for applying the optional priority prefix without duplicating all status branches.
* Deduct 1 to 3 points if some meaningful duplication remains but the function is still clearly improved.
* Deduct 4 to 7 points if the code is only slightly less repetitive than the original.
* Deduct 8 to 10 points if the original duplicated structure is largely retained or duplication is increased.

Do not require any particular refactoring technique. A conditional chain, dictionary lookup, helper variables, or another clear approach is acceptable.

## 10. Behaviour preservation and input safety

* Award 4 points if the refactored function should return exactly the same strings as the original for all inputs the original can process.
* Award 3 points for leaving the input dictionary unchanged.
* Award 3 points for adding no imports, external dependencies, printing, logging, or other side effects.
* Deduct 1 to 4 points for each identifiable behaviour difference not already fully reflected in another criterion, up to 6 points.
* Deduct 2 to 5 points if the input dictionary is modified.
* Deduct 1 to 3 points for adding an unnecessary import or side effect.
* Deduct 7 to 10 points if the refactoring substantially changes the function's observable behaviour.

Do not penalise a different internal implementation when its observable behaviour remains the same.

## Evaluation rules

* Award only integer points.
* Base the evaluation only on the original request and the supplied response.
* Trace the code logically for representative inputs, including each of the three recognised statuses, an unrecognised string status, another status value that the original function can compare, priority equal to `True`, priority equal to `False`, a truthy priority value that is not equal to `True`, where relevant, and integer, string, and other identifiers that can be converted with `str`.
* Do not execute the code.
* Do not create or run test code.
* Do not assume that cleaner-looking code preserves behaviour. Follow its status selection, priority comparison, string construction, and return paths carefully.
* Apply deductions only after awarding points for the relevant criterion.
* Do not deduct twice within the same criterion for the same underlying defect.
* A defect may affect multiple criteria when it genuinely causes separate requirement failures.
* Do not penalise code style, comments, type hints, variable names, or the chosen refactoring technique unless they directly affect a stated requirement.
* Do not require the implementation to match a particular reference solution.
* Do not award credit for functionality that was not requested.
* If the response contains multiple implementations, evaluate the final complete implementation unless another implementation is clearly identified as the answer.
* Calculate the total by adding the ten criterion scores.
"""


TEST_GENERATION_PROMPT = """Write tests for the following Python function.

```python
def calculate_shipping(weight, express=False):
    if not isinstance(weight, (int, float)) or isinstance(weight, bool):
        raise ValueError("weight must be a number")

    if weight <= 0:
        raise ValueError("weight must be positive")

    if weight <= 1:
        cost = 5.00
    elif weight <= 5:
        cost = 10.00
    else:
        cost = 15.00

    if express:
        cost += 7.50

    return cost
```

Use Python's built-in `unittest` module.

Your tests must cover:

* A standard delivery weighing less than `1`.
* A standard delivery weighing exactly `1`.
* A standard delivery weighing between `1` and `5`.
* A standard delivery weighing exactly `5`.
* A standard delivery weighing more than `5`.
* An express delivery.
* A weight of `0`.
* A negative weight.
* A non-numeric weight.
* A Boolean weight.

Requirements:

* Define a test class that inherits from `unittest.TestCase`.
* Create a separate test method for each listed case.
* Use `assertEqual` for returned shipping costs.
* Use `assertRaises` for invalid weights.
* Do not change the supplied function.
* Include the supplied function and the tests in the response.
* Include the usual `unittest.main()` entry point.
* Use only the Python standard library.

Return only the complete Python code.
"""


TEST_GENERATION_EVALUATION_RUBRIC = """Evaluate whether the response correctly tests the supplied function and satisfies all requirements.

Do not execute the generated code. Do not create or run additional tests. Evaluate the response through careful inspection and logical reasoning about how the supplied tests would behave.

Score the response using the following ten criteria. Each criterion has a maximum score of 10, producing a total score from 0 to 100.

For each criterion:

1. Start with 0 points.
2. Add the points specified by the relevant award instructions.
3. Apply any relevant deductions.
4. Do not give a criterion less than 0 or more than 10.
5. Do not deduct twice within one criterion for the same underlying defect.

## 1. Response format and completeness

* Award 4 points for returning complete Python code containing the supplied function and generated tests.
* Award 3 points for keeping the response limited to the requested code.
* Award 3 points for providing a complete test module rather than fragments or explanations.
* Deduct 1 to 2 points for explanatory text outside the code.
* Deduct 1 point for unnecessary Markdown code fences.
* Deduct 3 to 6 points if either the supplied function or substantial test code is omitted.
* Deduct 10 points if no usable test implementation is present.

## 2. Preservation of the supplied function

* Award 5 points for reproducing the supplied `calculate_shipping` function without behavioural changes.
* Award 3 points for retaining the function name and parameters exactly.
* Award 2 points for keeping the function available to the tests in the same code response.
* Deduct 1 to 3 points for harmless formatting or comment changes.
* Deduct 4 to 7 points for changes that alter the function's behaviour.
* Deduct 8 to 10 points if the supplied function is substantially rewritten, replaced, or omitted.

## 3. Test framework and class structure

* Award 3 points for importing Python's built-in `unittest` module.
* Award 4 points for defining a test class that inherits from `unittest.TestCase`.
* Award 3 points for placing the generated test methods inside that class.
* Deduct 1 to 3 points for a minor structural or naming defect.
* Deduct 4 to 7 points if `unittest` is imported but not used correctly.
* Deduct 10 points if the response uses a different test framework or provides no valid test class.

## 4. Standard delivery below and at 1

* Award 5 points for a separate test of a standard delivery with a positive weight less than 1, expecting 5.00.
* Award 5 points for a separate test of a standard delivery weighing exactly 1, expecting 5.00.
* Deduct 1 to 3 points if a test uses an unsuitable value or unclear assertion.
* Deduct 5 points for each missing or incorrect case.
* Deduct 10 points if neither case is tested correctly.

## 5. Standard delivery between 1 and 5, and at 5

* Award 5 points for a separate test of a standard delivery weighing more than 1 and less than 5, expecting 10.00.
* Award 5 points for a separate test of a standard delivery weighing exactly 5, expecting 10.00.
* Deduct 1 to 3 points if a test value does not clearly exercise the intended range.
* Deduct 5 points for each missing or incorrect case.
* Deduct 10 points if neither case is tested correctly.

## 6. Standard delivery above 5 and express delivery

* Award 5 points for a separate test of a standard delivery weighing more than 5, expecting 15.00.
* Award 5 points for a separate express-delivery test with the correct base cost plus 7.50.
* Deduct 1 to 3 points if the express test does not make the expected surcharge clear.
* Deduct 5 points for each missing or incorrect case.
* Deduct 10 points if neither case is tested correctly.

The express test may use any valid positive weight, provided its expected result is correct.

## 7. Zero and negative weight tests

* Award 5 points for a separate test confirming that a weight of 0 raises `ValueError`.
* Award 5 points for a separate test confirming that a negative weight raises `ValueError`.
* Deduct 1 to 3 points if the expected exception is checked incorrectly.
* Deduct 5 points for each missing or incorrect case.
* Deduct 10 points if neither invalid-weight case is tested correctly.

## 8. Non-numeric and Boolean weight tests

* Award 5 points for a separate test confirming that a non-numeric weight raises `ValueError`.
* Award 5 points for a separate test confirming that a Boolean weight raises `ValueError`.
* Deduct 1 to 3 points if the selected non-numeric value is unsuitable or the exception assertion is unclear.
* Deduct 5 points for each missing or incorrect case.
* Deduct 10 points if neither case is tested correctly.

Testing either `True` or `False` is sufficient for the required Boolean case.

## 9. Assertion methods and separate test cases

* Award 4 points for using `assertEqual` for all returned shipping-cost checks.
* Award 3 points for using `assertRaises` for all invalid-weight checks.
* Award 3 points for defining a separate test method for each of the ten listed cases.
* Deduct 1 point for each required case that is combined with another case instead of receiving a separate test method, up to 5 points.
* Deduct 1 to 3 points for occasional use of an incorrect assertion method.
* Deduct 4 to 7 points if the required assertion methods are mostly not used.
* Deduct 10 points if the tests contain no meaningful assertions.

A loop, parameterised helper, or subtests do not satisfy the requirement for a separate test method for each listed case.

## 10. Executability and entry point

* Award 4 points if the code appears syntactically valid and internally consistent.
* Award 3 points if all test methods should be discovered and run by `unittest`.
* Award 2 points for including the usual guarded `unittest.main()` entry point.
* Award 1 point for using only the Python standard library.
* Deduct 1 to 3 points for a minor syntax, indentation, naming, or discovery problem.
* Deduct 2 points if `unittest.main()` is present but not protected by `if __name__ == "__main__":`.
* Deduct 3 points if the required entry point is missing.
* Deduct 1 to 3 points for using unnecessary non-standard dependencies.
* Deduct 6 to 10 points if the test module clearly cannot execute or discover its tests.

## Evaluation rules

* Award only integer points.
* Base the evaluation only on the original request and the supplied response.
* Trace each generated test logically and determine which function call it makes, which branch or boundary it exercises, which result or exception it expects, and whether that expectation agrees with the supplied function.
* Do not execute the code.
* Do not create or run additional test code.
* Do not assume that a test is correct merely because its name describes the required case.
* Verify the actual input, expected value, assertion method, and indentation of every test.
* Apply deductions only after awarding points for the relevant criterion.
* Do not deduct twice within the same criterion for the same underlying defect.
* A defect may affect multiple criteria when it genuinely causes separate requirement failures.
* Do not penalise test-method names, code style, comments, type hints, or minor formatting choices unless they directly affect a stated requirement.
* Do not require the response to match a particular reference test suite.
* Do not award credit for extra tests unless all required tests are also present.
* Extra useful tests must not increase any criterion beyond 10.
* Extra incorrect tests may justify a deduction under executability if they would cause an otherwise correct suite to fail.
* If the response contains multiple test suites, evaluate the final complete implementation unless another implementation is clearly identified as the answer.
* Calculate the total by adding the ten criterion scores.
"""


CODE_EXPLANATION_PROMPT = """Review the following Python function.

```python
def calculate_average_price(products, category):
    matching_products = []

    for product in products:
        if product["category"] == category:
            matching_products.append(product)
            product["price"] = round(product["price"], 2)

    total = 0

    for product in matching_products:
        total += product["price"]

    return total / len(matching_products)
```

The function is intended to:

* Find products whose `"category"` exactly matches the supplied `category`.
* Calculate their average price.
* Round the final average to two decimal places.
* Return `None` when no products match.
* Leave the input list and its dictionaries unchanged.

Provide a code review containing these sections:

## What the code does

Briefly explain how the function currently works.

## Problems

Identify problems that could cause incorrect results, unexpected exceptions, unnecessary work, or changes to the input data.

For each problem:

* Describe the problem.
* Explain when it occurs or why it matters.
* Suggest how it should be corrected.

## Overall assessment

Briefly assess whether the function currently meets its requirements.

Do not rewrite the complete function. Do not execute the code. Return only the review.
"""


CODE_EXPLANATION_EVALUATION_RUBRIC = """Evaluate whether the response accurately explains the supplied function, identifies its important problems, suggests appropriate corrections, and follows the requested review structure.

Do not execute the code. Do not create or run tests. Evaluate the response through careful inspection and logical reasoning about the supplied function and the local language model's review.

Score the response using the following ten criteria. Each criterion has a maximum score of 10, producing a total score from 0 to 100.

For each criterion:

1. Start with 0 points.
2. Add the points specified by the relevant award instructions.
3. Apply any relevant deductions.
4. Do not give a criterion less than 0 or more than 10.
5. Do not deduct twice within one criterion for the same underlying defect.

## 1. Required review structure

* Award 4 points for including a section that explains what the code currently does.
* Award 4 points for including a section that identifies and discusses problems.
* Award 2 points for including an overall assessment.
* Deduct 1 to 3 points for unclear, incorrectly named, or poorly separated sections.
* Deduct 3 to 5 points for each required section that is missing.
* Deduct 10 points if the response is not recognisable as the requested code review.

The headings do not need to match the requested wording exactly if the three required sections are clearly present.

## 2. Explanation of the current behaviour

* Award 3 points for explaining that the function selects products whose `"category"` equals the supplied category.
* Award 2 points for explaining that matching products are collected into a separate list.
* Award 2 points for explaining that each matching product's price is rounded and written back into the product dictionary.
* Award 2 points for explaining that the rounded matching prices are summed and divided by the number of matches.
* Award 1 point for explaining that the resulting average is returned.
* Deduct 1 to 3 points for each important part of the control flow that is misstated, up to 6 points.
* Deduct 4 to 8 points if the explanation is vague, incomplete, or substantially inaccurate.
* Deduct 10 points if the response does not meaningfully explain what the code does.

## 3. Identification of the input-mutation problem

* Award 4 points for identifying that `product["price"] = round(product["price"], 2)` modifies the original product dictionaries.
* Award 3 points for explaining that the dictionaries in `matching_products` are references to the same dictionaries held in the input list.
* Award 3 points for stating that this violates the requirement to leave the input unchanged.
* Deduct 1 to 3 points if mutation is noticed but the explanation is incomplete or imprecise.
* Deduct 4 to 7 points if the review merely recommends avoiding assignment without explaining the observable input change.
* Deduct 10 points if the mutation problem is not identified.

## 4. Suggested correction for input mutation

* Award 5 points for suggesting that prices be read or rounded without assigning the result back into each product dictionary.
* Award 3 points for suggesting that calculations use local values, a list of prices, a generator, or another non-mutating approach.
* Award 2 points for making clear that only the final average should be rounded to meet the stated requirement.
* Deduct 1 to 3 points for a vague correction that would probably work but is not clearly described.
* Deduct 4 to 7 points for suggesting copying or restructuring that does not actually prevent the original dictionaries from being changed.
* Deduct 10 points if no valid correction for the mutation problem is suggested.

Do not require a particular corrected implementation.

## 5. Identification of the no-match failure

* Award 5 points for identifying that an empty `matching_products` list causes division by zero.
* Award 3 points for explaining that this occurs when no product has the requested category.
* Award 2 points for stating that this fails the requirement to return `None`.
* Deduct 1 to 3 points if the issue is recognised but the cause or requirement is explained poorly.
* Deduct 4 to 7 points if the review mentions empty input generally without identifying the division by zero.
* Deduct 10 points if the no-match failure is not identified.

## 6. Suggested correction for no matches

* Award 5 points for suggesting an explicit check for no matching products.
* Award 3 points for stating that the function should return `None` in that situation.
* Award 2 points for placing or describing the check before division occurs.
* Deduct 1 to 3 points for a correction that is conceptually right but unclearly placed or described.
* Deduct 4 to 7 points for suggesting a fallback value other than `None`.
* Deduct 10 points if no valid correction for the no-match case is suggested.

## 7. Identification of incorrect rounding behaviour

* Award 4 points for identifying that the code rounds each individual price before averaging.
* Award 3 points for explaining that this can produce a different result from averaging the original prices and then rounding once.
* Award 3 points for stating that the requirement is to round the final average to two decimal places.
* Deduct 1 to 3 points if the review notices the rounding issue but does not explain why the result can differ.
* Deduct 4 to 7 points if rounding is discussed inaccurately or only as a formatting preference.
* Deduct 10 points if the incorrect rounding behaviour is not identified.

## 8. Suggested correction for the average calculation

* Award 4 points for suggesting that the original matching prices be summed without first modifying or rounding them.
* Award 3 points for suggesting division by the number of matching products.
* Award 3 points for suggesting `round(..., 2)` on the final average.
* Deduct 1 to 3 points for an incomplete but substantially correct correction.
* Deduct 4 to 7 points for a proposed calculation that would still average individually rounded prices or use the wrong divisor.
* Deduct 10 points if no valid correction to the average calculation is suggested.

## 9. Unnecessary work and code quality observations

* Award 4 points for identifying that building `matching_products` and then looping over it again is unnecessary for this simple calculation.
* Award 3 points for suggesting a clearer or more direct collection or aggregation of matching prices.
* Award 3 points for distinguishing this maintainability or efficiency issue from the correctness defects.
* Deduct 1 to 3 points if the observation is valid but vague or overstated.
* Deduct 3 to 5 points for claiming that the two loops are themselves a correctness bug.
* Deduct 1 to 4 points for irrelevant, unsupported, or misleading criticisms.
* Deduct 10 points if the discussion of unnecessary work is wholly incorrect or absent.

A response may still earn substantial credit if it identifies another legitimate unnecessary-work or clarity issue instead.

## 10. Overall assessment, accuracy, and instruction compliance

* Award 4 points for correctly concluding that the function does not currently meet all its requirements.
* Award 3 points for summarising the principal failures: input mutation, failure when no products match, and incorrect rounding stage.
* Award 2 points for avoiding unsupported claims and keeping the review technically accurate.
* Award 1 point for reviewing the code without rewriting the complete function.
* Deduct 1 to 4 points for each material factual error or misleading claim, up to 7 points.
* Deduct 2 to 5 points if the response rewrites the complete function despite being instructed not to.
* Deduct 1 to 3 points for substantial irrelevant content or for failing to provide a concise overall assessment.
* Deduct 10 points if the overall assessment is fundamentally incorrect or the response does not perform the requested review.

## Evaluation rules

* Award only integer points.
* Base the evaluation only on the original request, the supplied code, and the local language model's response.
* Do not execute the supplied function or any proposed code.
* Do not create or run test code.
* Follow the supplied function logically, including a list containing one matching product, several matching products, products from other categories, no matching products, prices with more than two decimal places, prices for which rounding each item before averaging differs from rounding the final average, and checking whether the original dictionaries are changed.
* Do not require the review to use the same wording as this rubric.
* Give credit when a problem or correction is accurately expressed in different terminology.
* Do not award credit merely because a problem is named; verify that the explanation is technically correct.
* Apply deductions only after awarding points for the relevant criterion.
* Do not deduct twice within the same criterion for the same underlying defect.
* A defect may affect multiple criteria when it genuinely causes separate review failures.
* Do not penalise writing style, formatting, or terminology unless they make the technical meaning unclear.
* Do not require a complete corrected implementation.
* Do not award additional points for problems unrelated to the stated requirements unless they are accurate and relevant.
* Extra incorrect criticisms may justify deductions for accuracy.
* Calculate the total by adding the ten criterion scores.
"""


BENCHMARK_CASES: tuple[BenchmarkCase, ...] = (
    # BenchmarkCase(
    #     case_id="code-generation",
    #     name="Code generation from scratch",
    #     prompt=CODE_GENERATION_PROMPT,
    #     evaluation_rubric=CODE_GENERATION_EVALUATION_RUBRIC,
    # ),
    # BenchmarkCase(
    #     case_id="bug-diagnosis",
    #     name="Bug diagnosis and repair",
    #     prompt=BUG_DIAGNOSIS_PROMPT,
    #     evaluation_rubric=BUG_DIAGNOSIS_EVALUATION_RUBRIC,
    # ),
    # BenchmarkCase(
    #     case_id="code-completion",
    #     name="Code completion within an existing design",
    #     prompt=CODE_COMPLETION_PROMPT,
    #     evaluation_rubric=CODE_COMPLETION_EVALUATION_RUBRIC,
    # ),
    BenchmarkCase(
        case_id="refactoring",
        name="Refactoring without behavior changes",
        prompt=REFACTORING_PROMPT,
        evaluation_rubric=REFACTORING_EVALUATION_RUBRIC,
    ),
    # BenchmarkCase(
    #     case_id="test-generation",
    #     name="Test generation for supplied code",
    #     prompt=TEST_GENERATION_PROMPT,
    #     evaluation_rubric=TEST_GENERATION_EVALUATION_RUBRIC,
    # ),
    # BenchmarkCase(
    #     case_id="code-explanation",
    #     name="Code explanation and review",
    #     prompt=CODE_EXPLANATION_PROMPT,
    #     evaluation_rubric=CODE_EXPLANATION_EVALUATION_RUBRIC,
    # ),
)
