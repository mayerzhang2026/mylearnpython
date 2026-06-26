from os.path import sep

import numpy as np
from numpy import pi
from numpy import newaxis

a =np.arange(15).reshape(3,5)
# print(a)
print(f"{a},\n该数组维度：{a.shape},数组维度数量：{a.ndim},数组中元素类型数量：{a.dtype.name},数组的总元素数量：{a.size}")
# print(a.shape)
# print(a.ndim)
# print(a.dtype.name)
# print(a.size)
print(type(a))
print("-"*20)
a_1 = np.arange(60).reshape(3,4,5)

print(f"{a_1},\n该数组维度：{a_1.shape},数组维度数量：{a_1.ndim},数组中元素类型数量：{a_1.dtype.name},数组的总元素数量：{a_1.size}")
print("-"*20)

a_2 = np.arange(360).reshape(3,4,5,6)
print(f"{a_2},\n该数组维度：{a_2.shape},数组维度数量：{a_2.ndim},数组中元素类型数量：{a_2.dtype.name},数组的总元素数量：{a_2.size}")
print("-"*20)

c = np.array([1.2,3.5,5.1])
print(f"使用np.newaxis拓展维度之后的数组：{c[:,np.newaxis]}，原来的数组：{c}")
print(f"{c},\n该数组维度：{c.shape},数组维度数量：{c.ndim},数组中元素类型数量：{c.dtype.name},数组的总元素数量：{c.size}")

print("-"*20)


b = np.array([5,7,8])
print(b)
print(type(b))


c = np.array([1.2,3.5,5.1])
print(c.dtype)


arr3 = np.array([[[1, 2], [3, 4]],
                 [[5, 6], [7, 8]]])
print(arr3)
print(arr3.shape)
# -------------------------------------------------------
print("-"*20)
d = np.array([2,3,4,5])
print(f"{d},元素类型为：{d.dtype}")

print("-"*20)
d_1 = np.array([1.2, 3.5, 5.1])
print(f"{d_1},元素类型为：{d_1.dtype}")

print("-"*20)
d_2 = np.array([(1.5, 2, 3), (4, 5, 6)])
print(f"{d_2},元素类型为：{d_2.dtype}")
print("-"*20)

d_3= np.array([[1, 2], [3, 4]], dtype=complex)
print(f"{d_3},元素类型为：{d_3.dtype}")
print("-"*20)

d_4 = np.zeros((3,4,5,6))
print(f"{d_4},元素类型为：{d_4.dtype}")

print("-"*20)
d_5 = np.ones((2,3,4),dtype=np.int16)
print(f"{d_5},元素类型为：{d_5.dtype}")
print("-"*20)

d_6 = np.empty((2, 3))
print(f"{d_6},元素类型为：{d_6.dtype}")
print("-"*20)


e = np.arange(10, 30, 5)
print(f"{e},元素类型为：{e.dtype}")
print("-"*20)



# 基本运算
g = np.array([20,30,40,50,60])
g_1 = np.arange(5)
print(f"基本运算：g：{g},g_1:{g_1}")
print(f"g-g_1 = ：{g - g_1}")
print(f"g_1的平方运算：{g_1 **2}")
print(f"10 * np.sin(g_1):{10 * np.sin(g_1)}")


# 数组乘积以及矩阵乘法
A = np.array([[1,1],[0,1]])
B = np.array([[2,0],[3,4]])
# *是逐元素操作的
print(f"A*B:\n{A * B}")
# @矩阵乘法
print(f"A@B:\n{A @ B}")
print(f"dot(A,B):\n{np.dot(A,B)}")
print("-"*20)


# 随机数生成器
# ----------------------------------------------
rg1 = np.random.default_rng(1)
rg2 = np.random.default_rng(10)
rg3 = np.random.default_rng(1)
print(f"种子1的前5个随机数：{[rg1.random() for _ in range(50)]}")
print(f"种子2的前5个随机数：{[rg2.random() for _ in range(50)]}")
print(f"种子3的前5个随机数：{[rg3.random() for _ in range(50)]}")
# 生成[0,1)之间的浮点数
# 单个浮点数
ag = rg1.random()
# 长度 3 的一维数组
bg = rg1.random(4)
# 2x3 的二维数组
cg = rg2.random((2,3))

print("random():",ag,bg,cg,sep ='\n')
# 生成随机整数（低闭高开）
e =rg1.integers(low=0,high=10)
e1 =rg1.integers(5,15,size=5)
e2 = rg1.integers(0,100,size=(2,3))
print("\nintegers():",e,e1,e2,sep='\n')
print("-"*20)
# 标准正态分布（均值为0，标准差为1）

e3 = rg1.normal(loc=0,scale=1,size=5)
print("\nnormal():",e3)
# 均匀分布
e5 = rg1.uniform(low=2.5,high=5.5,size=4)
print("\nuniform():",e5)
print("-"*20)
# 从数组中随机选择
arr = np.array([10,20,30,40,50,60])
# 不重复抽取3个
i = rg1.choice(arr,size=3,replace=False)
# 可重复抽取5个
j = rg1.choice(arr,size=5,replace=True)
print("\nchoice():",i,j,sep ='\n')
print("-"*20)
# 随机排列
original = np.arange(10)
k = rg1.permutation(original)
print("返回打乱后的新数组：",original,"->",k)
#  洗牌（原地打乱）
# 直接修改 original 数组
rg1.shuffle(original)
print("shuffle():",original)
print("-"*20)
# --------------------------------------------------------

rg4 = np.random.default_rng(20)
g = np.ones((2,3),dtype=int)
print(g)
g_1 = rg4.random((2,3))
print(g_1)
g*=3
print(g)

g_1+=g
print(g_1)
print("-"*20)
# -----------------------------------------------------------


np.linspace(0, 2, 9)                   # 9 numbers from 0 to 2

x = np.linspace(0, 2 * pi, 100)        # useful to evaluate function at lots of points
print(x)
f = np.sin(x)
print(f)
print("-"*20)
# ---------------------------------
h1 = np.ones(3,dtype=np.int32)
h2 = np.linspace(0,pi,3)
h3 = h1 +h2
print("h1为：",h1,"h2为：",h2,"h=h1+h2=",h3)
print(f"h1数组类型：{h1.dtype.name},h2数组类型为：{h2.dtype.name},h3数组类型为：{h3.dtype.name}")

h5 =np.exp(h3 * 1j)
print(f"h5为：{h5},其类型为：{h5.dtype.name}")
print("-"*20)

# 许多一元运算，例如计算数组中所有元素的总和，都实现为 ndarray 类的*方法*
g2 = rg1.random((2,3))
print(f"g2为：{g2},元素求和：{g2.sum()},最小值：{g2.min()},最大值：{g2.max()}")
print("-"*20)

j1 = np.arange(12).reshape(3, 4)
print(j1)
print(f"sum of each j1 column:{j1.sum(axis= 0 )},min of each row:{j1.min(axis=1)},对数组j1 沿着 列方向（水平方向）进行累加求和，即对每一行从左到右依次累加:{j1.cumsum(axis=1)}")
print("-"*20)

# 这些函数在数组上逐元素操作，产生一个数组作为输出。
# --------------------------------------------------
j2 = np.arange(3)
print(j2)
print(np.exp(j2))
print(np.sqrt(j2))
j3 = np.array([2,-1,4])
print(np.add(j2,j3))


# **一维**数组可以像 列表 和其他 Python 序列一样进行索引、切片和迭代。

j5 = np.arange(10)**3

print(f"j5为：{j5},j5[2]为:{j5[2]},j5[2:5]为:{j5[2:5]}")
# 从0到6每隔一个元素设置为1000
j5[:6:2]=1000
print(f"j5为：{j5}")
print(j5[::-1])

for i in j5:
    print(i **(1/3))
print("-"*20)
# 自定义数组的生成方式
# --------------------------------

def  f(x,y):
    return 10 * x + y
k = np.fromfunction(f,(5,4),dtype= int)
print(k)
print(f"2行3列为：{k[2,3]},第0到5行（不含）中 每行的第1列：{k[0:5,1]},所有行的第一列：{k[:,1]},第1行到第3行（不含）的所有元素：{k[1:3,:]}")

"""
b[i] 中的方括号表达式被视为 i，后跟任意数量的 : 以表示剩余的轴。NumPy 还允许你使用点来表示 b[i, ...]。
**点**（...）代表任意数量的冒号，直到生成一个完整的索引元组。例如，如果 x 是一个具有 5 个轴的数组，那么

x[1, 2, ...] 等同于 x[1, 2, :, :, :]，
x[..., 3] 等同于 x[:, :, :, :, 3]，
x[4, ..., 5, :] 等同于 x[4, :, :, 5, :]。

"""

k_1 = np.array([[[  0,  1,  2],  # a 3D array (two stacked 2D arrays)
               [ 10, 12, 13]],
              [[100, 101, 102],
               [110, 112, 113]]])
print(f"k_1为：\n{k_1},\n其形状为：\n{k_1.shape},\n第一个轴的k_1[1,:,:]为：\n{k_1[1,:,:]},\n第3个轴的k_1[:,:,2]为{k_1[:,:,2]}")
print("-"*20)

# 对多维数组进行*迭代*是针对第一个轴进行的。
for row in k:
    print(row)
# 然而，如果想对数组中的每个元素执行操作，可以使用 flat 属性，它是一个*迭代器*，可以遍历数组的所有元素。
for element in k.flat:
    print(element)
print("-"*20)

k_2 = np.floor(10 * rg4.random((3,4)))
print(f"k_2为：{k_2},k_2的形状为：{k_2.shape}")
# k_3 = k_2.ravel()
# print(f"k_3为：{k_3},k_2为：{k_2}")
# k_3[0] =99
# print(f"k_3为：{k_3},k_2为：{k_2}")
# 改变矩阵形状
print(f"更改数组形状为：{k_2.reshape(6,2)}")
# 矩阵转秩
print(f"矩阵转秩为：{k_2.T},k_2为{k_2}")
k_2.resize((2,6))
print(f"通过resize()方法在原数组基础上修改：{k_2}")

print("-"*20)

#可以将多个数组沿不同轴堆叠在一起。
duidie = np.floor(10 * rg1.random((2,2)))
duidie_2 = np.floor(10 * rg2.random((2,2)))
print(f"数组1为：\n{duidie},\n数组2为：\n{duidie_2}")
print(f"按照维度0拼接，即为axis=0，即按照行拼接:\n{np.vstack((duidie,duidie_2))}")
print(f"按照维度1拼接，即为axis=1，即按照列拼接:\n{np.hstack((duidie,duidie_2))}")
print("-"*20)


#column_stack 函数
"""
np.column_stack 的固定规则
输入为一维数组（如 shape (N,)）：先将每个一维数组转换为列向量（shape (N,1)），然后水平拼接（沿 axis=1），得到 (N, M) 的二维数组，其中 M 是输入数组的个数。
输入为二维数组（如 shape (N, L)）：直接沿 axis=1 水平拼接，要求行数相同，结果列数相加
"""
# np.column_stack(duidie,duidie_2)
print(f"使用column_stack 函数:\n{np.column_stack((duidie,duidie_2))}")
columns_s1 =np.array([4,2])
columns_s2 =np.array([5,8])
print(f"使用column_stack 函数:\n{np.column_stack((columns_s1,columns_s2))},其中，colums_s1的形状为：{columns_s1.shape},colums_s2的形状为：{columns_s2.shape}")

print(f"使用np.hstack()函数按列拼接：\n{np.hstack((columns_s1, columns_s2)) }")
print(f"使用np.vstack()函数按行拼接：\n{np.vstack((columns_s1, columns_s2)) }")
print("-"*20)

# np.c_  np.r_
"""
np.c_ 将每个一维数组视为列向量（即形状变为 (3,1)）
然后把这些列向量并排放置（沿第二轴拼接）
最终得到一个二维数组，形状为 (3,2)

[[1 4]
 [2 5]
 [3 6]]
"""
# 1维数组
c_1 = np.array([1,2,3])
c_2 = np.array([4,5,6])
result = np.c_[c_1,c_2]
result_r = np.r_[c_1,c_2]
print(f"result:{result},result_r:{result_r}")
print("-"*20)
# 2维数组

result_2 = np.arange(24).reshape(2, 3, 4)   # 形状 (2,3,4)
print(result_2.shape,result_2.ndim)
result_2_r = np.arange(8).reshape(2,1,4) # 形状 (2,1,4)
# result = np.c_[result_2,result_2_r]
result = np.concatenate((result_2, result_2_r), axis=1)
# result_r = np.r_[result_2,result_2_r]

print(f"result_2:\n{result_2},\nresult_2_r:\n{result_2_r}")
print("-"*20)
# np.r_
# 1维度数组
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
c = np.r_[a, b]        # [1 2 3 4 5 6]
d = np.r_[a, [7,8], b] # [1 2 3 7 8 4 5 6]
e = np.r_[1:4, 0, 4]
print(f"c:{c},d:{d},e:{e}")

# np.r_应用二维数组
print("-"*20)
A = np.array([[1, 2], [3, 4]])   # (2,2)
B = np.array([[5, 6]])           # (1,2)
C = np.r_[A, B]
C_2 = np.concatenate((A, B), axis=0)
print(f"C:{C},\nC_2:{C_2}")

# 切割数组  使用 hsplit，你可以沿着数组的水平轴将其分割，方法是指定要返回的等大数组的数量，或者指定分割后的列。
# vsplit，vsplit 沿垂直轴分割，而 array_split 允许指定沿哪个轴进行分割。

split_1 =np.floor(10 * rg1.random((4, 15)))
print(f"slit_1数组为：{split_1},\n按行切割后的数组为(均匀分割)：\n{np.hsplit(split_1,3)},\n通过指定分割的列进行分割：\n{np.hsplit(split_1,(3,4))}")
print(f"slit_1数组为：{split_1},\n切按列割后的数组为(均匀分割)：\n{np.vsplit(split_1,2)},\n通过指定分割的行进行分割：\n{np.vsplit(split_1,(2,3))}")
print("-"*20)

#复制和视图
# 完全不复制
arr_1 = np.array([[ 0,  1,  2,  3],
              [ 4,  5,  6,  7],
              [ 8,  9, 10, 11]])
arr_2 = arr_1
# # True
print(arr_2 is arr_1)
print("-"*20)


#视图或浅拷贝
# 不同的数组对象可以共享相同的数据。 view 方法创建了一个查看相同数据的新数组对象。
arr_3 = arr_1.view()
# False
print(arr_3 is arr_1)
# True
print(arr_3.base is arr_1)
print(arr_3.flags.owndata)
arr_4 = arr_3.reshape(2,6)
print(arr_4.shape,arr_1.shape)
arr_4[0,4] = 1234
"""
arr_1为：
[[   0    1    2    3]
 [1234    5    6    7]
 [   8    9   10   11]]
 
 arr_4为：
[[   0    1    2    3 1234    5]
 [   6    7    8    9   10   11]]

"""
print(f"arr_1为：{arr_1},\narr_4为：\n{arr_4}")
print("-"*20)

"""
arr_1为：[[   0   10   10    3]
 [1234   10   10    7]
 [   8   10   10   11]]

"""
arr_5 = arr_1[:,1:3]
arr_5[:] = 10
print(f"arr_1为：{arr_1}")

# 深拷贝
arr_6 = arr_1.copy()
print(f"arr_6 是 arr_1吗？{arr_6 is arr_1},arr_6.base is arr_1吗？{arr_6.base is arr_1}")
arr_6[0,0] = 9000
"""
arr_6为：
[[9000   10   10    3]
 [1234   10   10    7]
 [   8   10   10   11]],
arr_1为：
[[   0   10   10    3]
 [1234   10   10    7]
 [   8   10   10   11]]

"""
print(f"arr_6为：\n{arr_6},\narr_1为：\n{arr_1}")
print("-"*20)

# 向量量化,分类
observation = np.array([111,188])
codes = np.array([[102.0, 203.0],
               [132.0, 193.0],
               [45.0, 155.0],
               [57.0, 173.0]])
diff = codes - observation
dist = np.sqrt(np.sum(diff **2 ,axis = -1 ))
print(f"距离观察值最近的点：{np.argmin(dist)}")
print("-"*20)

# 使用索引数组进行索引
arr_7 = np.arange(12) ** 2
index_1 = np.array([1,1,3,8,5])
print(f"arr_7为：{arr_7},使用索引数组进行索引得到：{arr_7[index_1]}")
index_2 = np.array([[3,4],[9,7]])
print(f"使用索引数组index_2进行索引得到：\n{arr_7[index_2]}")
print("-"*20)

# 当被索引的数组 a 是多维的时，单个索引数组会引用 a 的第一个维度
# shape（5，3）
palette = np.array([[0, 0, 0],         # black
                    [255, 0, 0],       # red
                    [0, 255, 0],       # green
                    [0, 0, 255],       # blue
                    [255, 255, 255]])  # white
print(f"palette为：{palette}")
# shape(2,4)
image = np.array([[0, 1, 2, 0],  # each value corresponds to a color in the palette
                  [0, 3, 4, 0]])
print(f"image为：{image}")
# 结果数组：(2,4)+(3,)=(2,4,3)
print(f"使用image索引palette数组得到：\n{palette[image]}")
print("-"*20)
# 高纬数组

arr_8 =np.arange(1200).reshape(25,4,4,3)
"""
[[[ 0  1  2  3]
  [ 4  5  6  7]
  [ 8  9 10 11]]

 [[12 13 14 15]
  [16 17 18 19]
  [20 21 22 23]]]
"""
# result[i, j, :] = palette[ image[i, j] , : ]
index_3 = np.arange(24).reshape(2,3,4)
print(f"arr_8数组为：\n{arr_8},其形状为：{arr_8.shape},\nindex_3数组为：\n{index_3},其形状为{index_3.shape}")
# (2, 3, 4, 4, 4, 3)
print(f"使用index_3数组索引arr_8数组得到：\n{arr_8[index_3]},其形状为：{arr_8[index_3].shape}")
print("-"*20)

# 我们还可以为多个维度提供索引。每个维度的索引数组必须具有相同的形状。index_4 和 index_5 必须具有相同的维度
# 索引个数 = 被索引数组的维度 → 结果形状 = 索引数组的广播形状（每个位置是标量）。
# 索引个数 < 被索引数组的维度 → 结果形状 = 索引数组的广播形状 + 被索引数组尾部未索引的维度（每个位置是子数组）。
arr_9 = np.arange(12).reshape(3, 4)
index_4 =np.array([[0, 1],
              [1, 2]])
index_5 = np.array([[2, 1],
              [3, 3]])
print(f"以index_4 和index_5 作为索引，arr_9[index_4,index_5]为：\n{arr_9[index_4,index_5]}")

arr_10 = np.arange(60).reshape(3, 4,5)
print(f"arr_10为：{arr_10}")
i = np.array([[0, 1],
              [1, 2]])
j = np.array([[2, 1],
              [3, 3]])
# 索引维度 < arr_9维度
# 判断形状：（2，2）+（5，）=（2，2，5）
print(f"arr_10[i,j]为：\n{arr_10[i,j]}")
# a 的形状是 (3, 4)
# 索引 : 对应第0维：保留原大小 3
# 索引 j 对应第1维：因为 j 是形状 (2,2) 的数组，它会替代原来的第1维，并将自己的形状 (2,2) 添加到结果中。
# 因此最终结果形状 = (3,) + (2,2)+(5,) = (3,2,2,5)。
# 对于 a 的每一行（共3行），取该行在 j 指定的列索引上的元素。
print(f"切片作为索引进行索引arr_10[:,j]:{arr_10[:,j]}")


# 使用数组进行索引的另一个常见用途是搜索时间序列的最大值
my_time = np.linspace(20,145,5)
print(f"time:{my_time}")

my_data =np.sin(np.arange(20)).reshape(5,4)
print(f"my_data:{my_data}")

ind = my_data.argmax(axis=0)





