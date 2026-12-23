import numpy as np


def calculate(list):
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")

    matrix = np.array(list).reshape(3, 3)

    functions = {
        'mean': np.mean,
        'variance': np.var,
        'standard deviation': np.std,
        'max': np.max,
        'min': np.min,
        'sum': np.sum,
    }

    calculations = {}
    for name, func in functions.items():
        calculations[name] = [
            func(matrix, axis=0).tolist(),  # theo cột
            func(matrix, axis=1).tolist(),  # theo hàng
            func(matrix).item(),            # toàn bộ ma trận
        ]

    return calculations
