# 矩阵基础运算模块
# 在One的基础上用类进行封装
class Matrix:

    # 构造函数：用列表直接初始化矩阵
    def __init__(self, data):

        # 判断输入的列表是否符合要求
        if len(data) == 0 or len(data[0]) == 0:
            raise ValueError("矩阵不能为空")
        for i in range(len(data)):
            if len(data[i]) != len(data[0]):
                raise ValueError("矩阵各行长度须一致，请规范创建")

        # 矩阵初始化：使矩阵拥有了三个成员
        self.data = data  # 矩阵内容
        self.rows = len(data)  # 行数
        self.cols = len(data[0])  # 列数

    # 成员函数：加法、乘法、转置

    # 矩阵加法
    def MatrixAdd(self, other):
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("不能相加")

        Result = []
        for i in range(self.rows):
            temp = []
            for j in range(self.cols):
                temp.append(self.data[i][j] + other.data[i][j])
            Result.append(temp)

        return Matrix(Result)

    # 矩阵乘法
    def MatrixMult(self, other):
        if self.cols != other.rows:
            raise ValueError("无法相乘")

        Result = []
        for i in range(self.rows):
            temp = []
            for j in range(other.cols):
                item = 0
                for k in range(self.cols):
                    item += self.data[i][k] * other.data[k][j]
                temp.append(item)
            Result.append(temp)

        return Matrix(Result)

    # 矩阵转置
    def MatrixTran(self):
        Result = []
        for i in range(self.cols):
            temp = []
            for j in range(self.rows):
                temp.append(self.data[j][i])
            Result.append(temp)

        return Matrix(Result)

    # 定义对象被转换成字符串时，应该呈现什么内容
    """
    由于print()会尝试将输出对象转换成字符串
    所以借此函数完成了对对象输出的规范
    """

    def __str__(self):
        return str(self.data)  # 只输出列表内容（python自带的类型可被直接输出）


# 测试
if __name__ == "__main__":
    A = Matrix([[1, 2], [3, 4]])
    B = Matrix([[5, 6], [7, 8]])

    print("矩阵A：", A)
    print("矩阵B：", B)

    print("矩阵加法：")
    print(A.MatrixAdd(B))

    print("矩阵乘法：")
    print(A.MatrixMult(B))

    print("矩阵A转置：")
    print(A.MatrixTran())
