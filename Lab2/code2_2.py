# Лабораторная работа 2: матрица и базовые операции с ней

class Matrix:
    """Матрица хранится как список списков."""

    def __init__(self, data: list[list[float]]) -> None:
        self.data = data

    def __add__(self, other: "Matrix") -> "Matrix":
        # сложение матриц
        result: list[list[float]] = []
        for i in range(len(self.data)):
            row: list[float] = []
            for j in range(len(self.data[i])):
                row.append(self.data[i][j] + other.data[i][j])
            result.append(row)
        return Matrix(result)

    def __mul__(self, other: "Matrix | float") -> "Matrix":
        # умножение на скаляр
        if isinstance(other, (int, float)):
            result: list[list[float]] = []
            for row in self.data:
                new_row: list[float] = []
                for x in row:
                    new_row.append(x * other)
                result.append(new_row)
            return Matrix(result)

        # умножение матриц
        result = []
        for i in range(len(self.data)):
            row = []
            for j in range(len(other.data[0])):
                s = 0
                for k in range(len(other.data)):
                    s += self.data[i][k] * other.data[k][j]
                row.append(s)
            result.append(row)
        return Matrix(result)

    def transpose(self) -> "Matrix":
        # транспонирование
        result: list[list[float]] = []
        for j in range(len(self.data[0])):
            row: list[float] = []
            for i in range(len(self.data)):
                row.append(self.data[i][j])
            result.append(row)
        return Matrix(result)

    def determinant(self) -> float:
        # определитель через разложение по первой строке
        if len(self.data) == 1:
            return self.data[0][0]
        det = 0
        for j in range(len(self.data[0])):
            minor = []
            for i in range(1, len(self.data)):
                row = []
                for k in range(len(self.data[i])):
                    if k != j:
                        row.append(self.data[i][k])
                minor.append(row)
            det += (-1) ** j * self.data[0][j] * Matrix(minor).determinant()
        return det

    def __str__(self) -> str:
        return str(self.data)


# функциональный стиль
# матрица - это просто список списков, операции - это функции

def add(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
    result: list[list[float]] = []
    for i in range(len(a)):
        row: list[float] = []
        for j in range(len(a[i])):
            row.append(a[i][j] + b[i][j])
        result.append(row)
    return result


def multiply(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
    result: list[list[float]] = []
    for i in range(len(a)):
        row: list[float] = []
        for j in range(len(b[0])):
            s = 0
            for k in range(len(b)):
                s += a[i][k] * b[k][j]
            row.append(s)
        result.append(row)
    return result


def multiply_scalar(a: list[list[float]], k: float) -> list[list[float]]:
    result: list[list[float]] = []
    for row in a:
        new_row: list[float] = []
        for x in row:
            new_row.append(x * k)
        result.append(new_row)
    return result


def transpose(a: list[list[float]]) -> list[list[float]]:
    result: list[list[float]] = []
    for j in range(len(a[0])):
        row: list[float] = []
        for i in range(len(a)):
            row.append(a[i][j])
        result.append(row)
    return result


def determinant(a: list[list[float]]) -> float:
    if len(a) == 1:
        return a[0][0]
    det = 0
    for j in range(len(a[0])):
        minor = []
        for i in range(1, len(a)):
            row = []
            for k in range(len(a[i])):
                if k != j:
                    row.append(a[i][k])
            minor.append(row)
        det += (-1) ** j * a[0][j] * determinant(minor)
    return det


if __name__ == "__main__":
    # ООП
    m1: Matrix = Matrix([[1, 2], [2, 3]])
    m2: Matrix = Matrix([[2, 5], [7, 9]])
    print("m1 =", m1)
    print("m2 =", m2)
    print("m1 + m2 =", m1 + m2)
    print("m1 * m2 =", m1 * m2)
    print("m1 * 2 =", m1 * 2)
    print("m2 транспонированная =", m2.transpose())
    print("det(m1) =", m1.determinant())

    # функциональный стиль
    print()
    a: list[list[float]] = [[1, 2], [2, 3]]
    b: list[list[float]] = [[2, 5], [7, 9]]
    print("a =", a)
    print("b =", b)
    print("a + b =", add(a, b))
    print("a * b =", multiply(a, b))
    print("a * 2 =", multiply_scalar(a, 2))
    print("b транспонированная =", transpose(b))
    print("det(a) =", determinant(a))
