# 主程序
from BasicMatrixTwo import Matrix
from BasicConvolutionTwo import Convolution


def test():

    # ==============================
    # 第一次卷积：输入两个通道，使用两个卷积核
    # ==============================

    B = [
        Matrix([[1, 2, 3, 4], [5, 6, 7, 8], [9, 1, 2, 3], [4, 5, 6, 7]]),
        Matrix([[2, 1, 0, 3], [4, 3, 2, 1], [0, 1, 4, 2], [3, 2, 1, 0]]),
    ]

    kernels1 = [
        [Matrix([[1, 0], [0, 1]]), Matrix([[0, 1], [1, 0]])],
        [Matrix([[1, 1], [0, 0]]), Matrix([[0, 0], [1, 1]])],
    ]

    # 创建第一次卷积层
    conv1 = Convolution(kernels1, stride=1)

    # 输出第一次卷积的输入矩阵
    print("========== 第一次卷积 ==========")
    print("输入矩阵：")
    for i in range(len(B)):
        print("输入通道", i + 1, "：")
        print(B[i])

    # 输出第一次卷积核
    print("第一次卷积核：")
    for i in range(len(kernels1)):
        print("第", i + 1, "个卷积核：")
        for j in range(len(kernels1[i])):
            print("对应输入通道", j + 1, "：")
            print(kernels1[i][j])

    # 执行第一次卷积
    Result1 = conv1.convolve_all_kernels(B)

    print("第一次卷积结果：")
    for i in range(len(Result1)):
        print("输出通道", i + 1, "：")
        print(Result1[i])

    # ==============================
    # 第二次卷积：将第一次卷积结果作为输入
    # ==============================

    kernels2 = [
        [Matrix([[1, 0], [0, 1]]), Matrix([[1, 1], [0, 0]])],
        [Matrix([[0, 1], [1, 0]]), Matrix([[0, 0], [1, 1]])],
    ]

    # 创建第二次卷积层
    conv2 = Convolution(kernels2, stride=1)

    print("\n========== 第二次卷积 ==========")

    print("第二次卷积输入矩阵：")
    for i in range(len(Result1)):
        print("输入通道", i + 1, "：")
        print(Result1[i])

    # 输出第二次卷积核
    print("第二次卷积核：")
    for i in range(len(kernels2)):
        print("第", i + 1, "个卷积核：")
        for j in range(len(kernels2[i])):
            print("对应输入通道", j + 1, "：")
            print(kernels2[i][j])

    # 执行第二次卷积
    Result2 = conv2.convolve_all_kernels(Result1)

    print("第二次卷积结果：")
    for i in range(len(Result2)):
        print("输出通道", i + 1, "：")
        print(Result2[i])


if __name__ == "__main__":
    test()
