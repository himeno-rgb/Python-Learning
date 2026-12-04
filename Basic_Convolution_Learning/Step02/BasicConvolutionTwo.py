# 多通道多卷积核卷积运算模块
# 用类封装

"""
算法说明：
·一个卷积核由多个二维矩阵组成（称为卷积核的深度），每个二维矩阵对应一个输入通道。
·每个二维矩阵分别与对应的输入通道进行卷积运算。
·将各个通道得到的卷积结果，按照对应位置相加。
·最终得到一个二维输出矩阵，也就是一个输出通道。
"""

"""
步长：卷积核进行卷积运算时一次滚动跨过的长度。
"""

"""
输入矩阵结构：
B = [
    Matrix(),  # 对应输入通道1
    Matrix(),  # 对应输入通道2
]
"""

"""
列表实现的卷积核组的结构：
kernels = [
    [K11, K12],  # 第一个卷积核
    [K21, K22]   # 第二个卷积核
]
·K是Matrix类的对象：同一个卷积核内部的所有二维矩阵必须具有相同尺寸。
·例子里只有两个输入通道，所以每个卷积核里面只有两个二维矩阵。
"""

from BasicMatrixTwo import Matrix


# 卷积层
class Convolution:
    # 构造函数：初始化卷积层
    def __init__(self, kernels, stride=1):  # 直接用一个完整的列表实现的卷积核组初始化
        # 合法性检查
        if len(kernels) == 0 or len(kernels[0]) == 0:
            raise ValueError("卷积核不能为空")

        if stride <= 0:
            raise ValueError("步长必须大于0")

        # 创造成员并初始化
        self.kernels = kernels  # 储存卷积核的数据
        self.in_channels = len(kernels[0])  # 输入通道数量
        self.out_channels = len(kernels)  # 输出通道数量（等同于卷积核数量）
        self.stride = stride  # 步长
        self.kernel_rows = kernels[0][0].rows  # 单个二维矩阵的行数
        self.kernel_cols = kernels[0][0].cols  # 单个二维矩阵的列数

    def convolve_one_kernel(self, B, kernel_index):  # 单卷积核—卷积运算函数
        # B是输入矩阵；kernel_index是检索现在使用卷积核组里面的第几个卷积核
        # 运算结果是一个输出通道

        kernel = self.kernels[kernel_index]

        if len(B) != self.in_channels:
            raise ValueError("输入通道数量错误")

        # 记录单个输入矩阵的规模
        input_rows = B[0].rows
        input_cols = B[0].cols

        # 计算输出矩阵的规模
        output_rows = (input_rows - self.kernel_rows) // self.stride + 1  # 整除再加一
        output_cols = (input_cols - self.kernel_cols) // self.stride + 1

        if output_rows < 1 or output_cols < 1:
            raise ValueError("卷积核过大")

        Result = []  # 输出结果

        # 两层循环负责遍历卷积核在输入矩阵上的各个起始位置
        for i in range(output_rows):  # 遍历输出的行
            temp = []  # 输出通道单行的元素
            for j in range(output_cols):  # 遍历输出的列

                item = 0  # 计算输出通道的一个元素
                for k in range(self.in_channels):  # 几个卷积结果相加的循环

                    # 两层循环完成一次卷积乘法
                    for u in range(self.kernel_rows):  # 遍历卷积核的行
                        for v in range(self.kernel_cols):  # 遍历矩阵的列
                            item += (
                                B[k].data[i * self.stride + u][j * self.stride + v]
                                * kernel[k].data[u][v]
                            )  # 核心公式
                    temp.append(item)

            Result.append(temp)

        return Matrix(Result)

    def convolve_all_kernels(self, B):  # 多卷积核运算，多个输出通道
        Output = []  # 输出通道的集合

        for i in range(self.out_channels):
            Output.append(self.convolve_one_kernel(B, i))

        return Output


# 测试
if __name__ == "__main__":

    # 创建两个输入通道
    B = [
        Matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]]),
        Matrix([[2, 3, 4], [5, 6, 7], [8, 9, 1]]),
    ]

    # 创建两个卷积核，每个卷积核包含两个二维矩阵
    kernels = [
        [Matrix([[1, 0], [0, 1]]), Matrix([[0, 1], [1, 0]])],
        [Matrix([[1, 1], [0, 0]]), Matrix([[0, 0], [1, 1]])],
    ]

    # 创建卷积对象
    conv = Convolution(kernels, stride=1)

    # 输出输入矩阵
    print("输入矩阵：")
    for i in range(len(B)):
        print("输入通道", i + 1, "：")
        print(B[i])

    # 执行多卷积核运算
    Result = conv.convolve_all_kernels(B)

    # 输出卷积结果
    print("卷积结果：")
    for i in range(len(Result)):
        print("输出通道", i + 1, "：")
        print(Result[i])
