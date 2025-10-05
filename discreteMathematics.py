import time
# 단계별 행렬 기록하기
def printMatrixStep(m, s):
    print(f"\n[Step {s}]")
    for row in m:
        print(["{:.2f}".format(x) for x in row])

# 가우스-조던 소거법으로 역행렬 계산
def gaussJordanInverse(m):
    n = len(m)
    # 단위행렬 생성
    identity = [[float(i == j) for j in range(n)] for i in range(n)]
    # 행렬 확장: [A | I]
    aug = [row[:] + identity[i][:] for i, row in enumerate(m)]

    step = 1
    printMatrixStep(aug, step)
    step += 1

    # 가우스-조던 소거법 수행
    for i in range(n):
        # 피벗 선택 (0일 경우 행 교환 필요)
        if aug[i][i] == 0:
            for k in range(i + 1, n):
                if aug[k][i] != 0:
                    aug[i], aug[k] = aug[k], aug[i]
                    print(f"\n[Step {step}]\n{i}행을 {k}행과 교환한다.")
                    printMatrixStep(aug, step)
                    step += 1
                    break
            else:
                raise ValueError("역행렬이 존재하지 않습니다.")

        # 피벗을 1로 만들기
        pivot = aug[i][i]
        aug[i] = [elem / pivot for elem in aug[i]]
        print(f"\n[Step {step}]\n{i}행을 피벗 {pivot:.2f}로 나눈다.")
        printMatrixStep(aug, step)
        step += 1

        # 다른 행을 0으로 만들기
        for j in range(n):
            if j != i:
                factor = aug[j][i]
                aug[j] = [aug[j][k] - factor * aug[i][k] for k in range(2 * n)]
                print(f"\n[Step {step}]\n{i}행 {j}열의 원소 {factor:.2f}를 제거한다.")
                printMatrixStep(aug, step)
                step += 1

    # [A | I] → [I | A⁻¹]
    inverse = [row[n:] for row in aug]
    return inverse

# 전치 행렬 구하기
def transposeMatrix(m):
    return [[m[j][i] for j in range(len(m))] for i in range(len(m[0]))]

# 소행렬 구하기
def getMatrixMinor(m, i, j):
    return [row[:j] + row[j+1:] for row in (m[:i] + m[i+1:])]

# 행렬식 계산하기
def getMatrixDeterminant(m):
    if len(m) == 1:
        return m[0][0]
    if len(m) == 2:
        return m[0][0]*m[1][1] - m[0][1]*m[1][0]

    determinant = 0
    for c in range(len(m)):
        determinant += ((-1) ** c) * m[0][c] * getMatrixDeterminant(getMatrixMinor(m, 0, c))
    return determinant

# 행렬식 존재 유무 확인하기
def has_inverse(m):
    determinant = getMatrixDeterminant(m)
    if abs(determinant) < 1e-10:
        raise ValueError("해당 행렬의 행렬식은 0입니다.")
        return False
    return True

# 역행렬 계산
def getMatrixInverse(m):
    determinant = getMatrixDeterminant(m)

    if len(m) == 1:
        return [[1.0 / m[0][0]]]
    if len(m) == 2:
        return [[m[1][1] / determinant, -1 * m[0][1] / determinant],
                [-1 * m[1][0] / determinant, m[0][0] / determinant]]

    cofactors = []
    for r in range(len(m)):
        cofactorRow = []
        for c in range(len(m)):
            minor = getMatrixMinor(m, r, c)
            cofactorRow.append(((-1) ** (r + c)) * getMatrixDeterminant(minor))
        cofactors.append(cofactorRow)

    adjugate = transposeMatrix(cofactors)

    for r in range(len(adjugate)):
        for c in range(len(adjugate)):
            adjugate[r][c] = adjugate[r][c] / determinant

    return adjugate

def getMatrix():
    n = int(input("정수 n을 입력하시오: "))
    mat = []

    print(f"{n}x{n} 행렬을 행 단위로 입력하시오.")
    for i in range(n):
        row = list(map(int, input().split()))
        if len(row) != n:
            raise ValueError(f"{n}개의 정수를 입력해야 한다.")
        mat.append(row)
    return mat


if __name__ == "__main__":
    mat = getMatrix()
    print("입력된 행렬:")
    for row in mat:
        print(row)
    print()

    if has_inverse(mat):
        start = time.perf_counter()
        inv1 = getMatrixInverse(mat)
        end = time.perf_counter()
        print("행렬식 방법 소요 시간:", end - start)

        start = time.perf_counter()
        inv2 = gaussJordanInverse(mat)
        end = time.perf_counter()
        print("\n가우스-조던 방법 소요 시간:", end - start)
    print()
    
    if inv1 == inv2:
        print("두 방법은 동일한 역행렬을 만든다.")
    else:
        print("두 방법은 다른 역행렬을 만든다.")

"""if __name__ == "__main__":
    mat = getMatrix()
    print("입력된 행렬:")
    for row in mat:
        print(row)

    if has_inverse(mat):
        inv = gaussJordanInverse(mat)

        print("가우스-조던 소거법으로 구한 역행렬")
        for row in inv:
            print(row)"""

"""if __name__ == "__main__":
    mat = getMatrix()
    print("입력된 행렬:")
    for row in mat:
        print(row)

    if has_inverse(mat):
        inv = getMatrixInverse(mat)

    print("입력된 행렬의 역행렬")
    for row in inv:
        print(row)
"""
"""if __name__ == "__main__":
    matrix = getMatrix()
    print("입력된 행렬:")
    for row in matrix:
        print(row)
"""

