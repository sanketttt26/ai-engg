def conditional_probability(p_a_and_b, p_b):
    if p_b <= 0:
        raise ValueError("P(B) must be positive")

    return p_a_and_b / p_b

result = conditional_probability(2/6, 3/6)

print(result)
