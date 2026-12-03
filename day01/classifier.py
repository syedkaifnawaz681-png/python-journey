def double_it(number):
    return number * 2
print(double_it(5))
assert double_it(2) == 4, "should double 2"

def clean_numbers(values):
    results = []
    for item in values:
        if isinstance(item, (int, float)) and not isinstance(item, bool):
            results.append(item * 2)
    return results
assert clean_numbers([1, "a", 2.5, None]) == [2, 5.0]
assert clean_numbers([]) == []
assert clean_numbers(["x", "y"]) == []
print("All cases passed")


