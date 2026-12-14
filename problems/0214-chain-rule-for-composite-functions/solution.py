import numpy as np

def compute_chain_rule_gradient(functions: list[str], x: float) -> float:
    result = 1.0

    for name in reversed(functions):
        if name == 'square':
            result *= 2 * x
            x = x ** 2

        elif name == 'sin':
            result *= np.cos(x)
            x = np.sin(x)

        elif name == 'exp':
            result *= np.exp(x)
            x = np.exp(x)

        elif name == 'log':
            result *= 1 / x
            x = np.log(x)

    return result