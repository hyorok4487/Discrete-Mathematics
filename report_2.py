def matrix_unit(A, B):
    size = len(A)
    result = [[0] * size for _ in range(size)]
    for i in range(size):
        for j in range(size):
            for k in range(size):
                result[i][j] |= A[i][k] & B[k][j]
    return result

def is_transitive(matrix):
    size = len(matrix)
    power = [row[:] for row in matrix]
    combined = [row[:] for row in matrix]
    for _ in range(1, size):
        power = matrix_unit(power, matrix)
        for i in range(size):
            for j in range(size):
                combined[i][j] |= power[i][j]
    return combined == matrix

def is_reflexive(matrix):
    size = len(matrix)
    for i in range(size):
        if matrix[i][i] != 1:
            return False
    return True

def is_symmetric(matrix):
    size = len(matrix)
    for i in range(size):
        for j in range(size):
            if i != j and matrix[i][j] != matrix[j][i]:
                return False
    return True

def is_equivalent(matrix):
    if is_reflexive(matrix) and is_transitive(matrix) and is_symmetric(matrix):
        return True
    return False

def equivalence_class(A, matrix):
    size = len(A)
    for i in range(size):
        print(f"[{i+1}] = {{", end="")
        first = True
        for j in range(size):
            if matrix[i][j] == 1:
                if not first:
                    print(", ", end="")
                print(j+1, end="")
                first = False
        print("}")

def reflexive_closure(matrix):
    size = len(matrix)
    for i in range(size):
        matrix[i][i] = 1
    return matrix

def symmetric_closure(matrix):
    size = len(matrix)
    for i in range(size):
        for j in range(size):
            if matrix[i][j] == 1 and matrix[j][i] == 0:
                matrix[j][i] = 1
            elif matrix[i][j] == 0 and matrix[j][i] == 1:
                matrix[i][j] = 1
    return matrix

def transitive_closure(matrix):
    size = len(matrix)
    result = [row[:] for row in matrix]

    for k in range(size):
        for i in range(size):
            if result[i][k]:
                for j in range(size):
                    result[i][j] |= result[k][j]
    return result

def print_matrix(matrix):
    size = len(matrix)
    for row in matrix:
        print(row)

def added_pairs(before, after):
    size = len(before)
    added = set()

    for i in range(size):
        for j in range(size):
            if before[i][j] == 0 and after[i][j] == 1:
                added.add((i+1, j+1))   # 1-based index로 반환

    return added

def apply_closure(matrix, closure_func, title):
    print_matrix(matrix)
    before = [row[:] for row in matrix]
    matrix = closure_func(matrix)
    print(f"{title}폐포(S):")
    print_matrix(matrix)
    print(f"S = R ∪ {added_pairs(before, matrix)}")
    print("-------------")
    return matrix

def main():
    A = [1, 2, 3, 4, 5]
    n = len(A)

    print("5 X 5 관계 행렬을 행 단위로 입력: ")
    matrix = [list(map(int, input().split())) for _ in range(n)]

    if is_equivalent(matrix):
        print("\n동치입니다.")
        equivalence_class(A, matrix)
        return

    print("\n동치가 아닙니다.")

    if not is_reflexive(matrix):
        matrix = apply_closure(matrix, reflexive_closure, "반사")
    if not is_symmetric(matrix):
        matrix = apply_closure(matrix, symmetric_closure, "대칭")
    if not is_transitive(matrix):
        matrix = apply_closure(matrix, transitive_closure, "추이")
    if is_equivalent(matrix):
        print("\n동치입니다.")
        equivalence_class(A, matrix)

if __name__ == "__main__":
    main()