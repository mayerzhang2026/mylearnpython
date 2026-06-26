import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D



cars =['bmw','audi','toyota','subaru']
# sort()函数永久排序
# cars.sort()
# print(cars)
# 相反排序
# cars.sort(reverse=True)
# print(cars)

# sorted()函数临时排序
# print("original list:")
# print(cars)

# print("\n sorted list:")
# print(sorted(cars))

# print(f"原始列表：{cars}")

# print("hello","world",'ni','hao')
# 反向打印列表
# cars.reverse()
# print(cars)

# 确定列表的长度
# len(cars)
# print(len(cars))

# 练习
#
# travel =['sanya','guilin','lijiang','kunming','wulumuqi','chengdu']
# print(travel)
# print(f"临时顺序排列:{sorted(travel)}")
# print(f"验证原来的顺序是否改变：{travel}")
# print(f"按照与字母顺序相反打印：{sorted(travel,reverse=True)}")
# print(f"验证原来的顺序是否改变：{travel}")
#
# travel.reverse()
# print(f"reverse修改列表顺序：{travel}")
#
# travel.reverse()
# print(f"reverse恢复列表顺序：{travel}")
#
# travel.sort()
# print(f"使用sort函数排序{travel}")
# travel.sort(reverse=True)
# print(f"使用sort函数修改列表反向排序{travel}")



import time
import random

# 模拟10000个用户
users = [f"user_{i}" for i in range(10000)]

# 方法1：遍历查询（慢）
def find_by_traversal(name):
    for user in users:  # 平均要查5000次
        if user == name:
            return user
    return None

# 方法2：索引查询（快）
user_index = {user: user for user in users}  # 建立索引

def find_by_index(name):
    return user_index.get(name)  # 1次查找！

# 性能测试
start = time.time()
for _ in range(1000):
    find_by_traversal("user_9999")
print(f"遍历查询耗时：{time.time() - start:.4f}秒")

start = time.time()
for _ in range(1000):
    find_by_index("user_9999")
print(f"索引查询耗时：{time.time() - start:.4f}秒")




def example_function(**kwargs):
    """展示kwargs的基本用法"""
    print(f"kwargs的类型：{type(kwargs)}")
    print(f"kwargs的内容：{kwargs}")
    print(f"kwargs的键：{kwargs.keys()}")
    print(f"kwargs的值：{kwargs.values()}")
    # 访问特定值
    if 'name' in kwargs:
        print(f"姓名：{kwargs['name']}")

    for key,value in kwargs.items():
        print(f"{key}:{value}")

example_function(name="张三",age = 30,city = '北京',job ="工程师")
print("-" * 30)


# 换一种写法

def example_function_2(name,age,city,job='engineer'):
    """展示kwargs的基本用法"""
    print(f"另一种写法---name:{name},所在地：{city},年龄：{age},工作：{job}")

job_info ={'name':"张三",'age':30,'city':'北京','job' :"工程师"}
example_function_2(**job_info)

# 以下方法等价
print([x**2 for x in range(10)])
print(list(map(lambda x:x**2,range(10))))
# print(map(lambda x:x**2,range(10)))





# 你的三维数组
arr3 = np.array([[[1, 2], [3, 4]],
                 [[5, 6], [7, 8]]])

# 获取所有点的坐标 (x, y, z) 和对应的值
x, y, z = [], [], []
values = []
for i in range(arr3.shape[0]):   # 深度 (层)
    for j in range(arr3.shape[1]): # 行
        for k in range(arr3.shape[2]): # 列
            x.append(j)   # 行索引作为 x 坐标
            y.append(k)   # 列索引作为 y 坐标
            z.append(i)   # 层索引作为 z 坐标
            values.append(arr3[i, j, k])

# 创建 3D 散点图
fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')
sc = ax.scatter(x, y, z, c=values, cmap='viridis', s=100, alpha=0.8)

# 设置坐标轴标签和范围
ax.set_xlabel('行 (axis 1)')
ax.set_ylabel('列 (axis 2)')
ax.set_zlabel('层 (axis 0)')
ax.set_xticks([0, 1])
ax.set_yticks([0, 1])
ax.set_zticks([0, 1])
ax.set_title('三维数组 (2,2,2) 可视化\n每个点表示一个元素，颜色代表数值')

# 添加颜色条
plt.colorbar(sc, label='数值')

# 为了让图形更好看，可以添加连线（把每个层内的点连成网格），但非必须
plt.show()