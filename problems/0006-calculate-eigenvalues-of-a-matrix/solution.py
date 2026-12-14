
def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    ## (alfa ** 2) - Tr(matrix) * alfa + det(matrix) = 0
    ## (alfa ** 2) - ( (a+c) * alfa ) + (a * d - b * c) = 0
    a, b = matrix[0]
    c, d = matrix[1]
    tr = a + d
    det = a*d - b*c
    D = tr**2 - 4*det
    x1 = (tr + D ** 0.5) / 2
    x2 = (tr - D ** 0.5) / 2
	return [x1, x2]