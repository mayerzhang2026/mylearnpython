# 元组（tuple）是Python中不可变（immutable）的序列类型。一旦创建，就不能修改其内容（不能增加、删除或替换元素）。元组通常用于存储不可变的数据集合，例如函数的多个返回值、数据库记录等。
# 元组的定义及基本使用
#方法1.使用园括号
from dis import pretty_flags

tuple_1 = (1,2,3,4,5)
tuple_2 =('apple','banana','orange')
tuple_3 = (1,'hello',3.14,True)
print(f"{tuple_1}----{tuple_2}------{tuple_3}")

# 空圆组
empty_tuple =()
print(f"空圆组：{empty_tuple}")

# 只有1个元素的元组（需要加一个逗号，）     类型为：<class 'tuple'>,元组为：(1,)
single_tuple = (1,)
print(f"仅有1个元素的元组，加逗号，类型为：{type(single_tuple)},元组为：{single_tuple}")
# 如果没有加逗号，则不是元组;               类型为：<class 'int'>，内容为：1
not_a_tuple =(1)
print(f"没有逗号的情况下，类型为：{type(not_a_tuple)}，内容为：{not_a_tuple}")

# 方法2：使用tuple()构造函数
# ---------------------------------------------------------------------
# --------------------------------------------------------------------
# 从列表创建元组        从列表创建元组：(1, 2, 3, 4, 5),类型为：<class 'tuple'>
tuple_from_list = tuple([1,2,3,4,5])
print(f"从列表创建元组：{tuple_from_list},类型为：{type(tuple_from_list)}")

# 从字符串创建元组       从字符串创建元组：('h', 'e', 'l', 'l', 'o', ' ', 'w', 'o', 'r', 'l', 'd'),类型为：<class 'tuple'>
tuple_from_string = tuple("hello world")
print(f"从字符串创建元组：{tuple_from_string},类型为：{type(tuple_from_list)}")

# 从范围创建元组         从范围创建元组：(0, 1, 2, 3, 4),类型为：<class 'tuple'>
tuple_from_range = tuple(range(5))
print(f"从范围创建元组：{tuple_from_range},类型为：{type(tuple_from_range)}")

#特殊创建方法
# 省略括号创建
point = 10,20
print(f"{point},类型为：{type(point)}")

# 多变量赋值   其本质是右边创建元组(10, 20, 30, 40)，然后解包给x,y,z,w
x,y,z,w = 10,20,30,40
print(f"多变量赋值的情况：{(x,y,z,w)}")

# 函数返回多个值（实际上返回的是元组）
def get_coordinates():
    return 10,20,30,40
coords = get_coordinates()
print(f"{coords},其类型为：{type(coords)}")

# 元组的基本特性
#
# -------------------------------------------------------------------------------------------------------------
#
# -------------------------------------------------------------------------------------------------------------
# 不可修改（最重要的特性）
my_tuple =(10,20,30,40,50,80,100,70)
#不能修改元素，否则会报错
try:
    my_tuple[0] =111
except TypeError as e:
    print(f"错误：{e}")

# 不能添加元素
try:
    my_tuple.append(6)
except AttributeError as e:
    print(f"错误：{e}")

# 不能删除元素
try:
    del my_tuple[0]
except TypeError as e:
    print(f"错误：{e}")
# 但可以重新给元组       这是创建新的元组，不是修改原元组
my_tuple =(1,2,3,4,5,6,7,8,9,10)
print(f"重新赋值后的元组：{my_tuple}")

# ---------------------------------------------------------------------------
# 有序性
# ---------------------------------------------------------------------------
print(f"0个元素：{my_tuple[0]},第5个元素：{my_tuple[5]}")
# 遍历元组
for i in my_tuple:
    print(f"遍历元组：{i}")

# ---------------------------------------------------------------------------
# 允许重复
# ---------------------------------------------------------------------------
tuple_with_duplicates =(1,2,3,3,3,5,4,5,2,7,9,9,5,7,6,1)
print(f"允许重复；{tuple_with_duplicates}")

# ---------------------------------------------------------------------------
# 可以嵌套
# ---------------------------------------------------------------------------
nested_tuple=((1,2),(3,4),(5,6),(7,8),(9,10))
print(f"元组第0个元素：{nested_tuple[0]}")
print(f"元组嵌套内的元素：{nested_tuple[1][1]}")

# 包含列表           (1, 2, 3, [4, 5, 6, 7])
mixed_tuple = (1,2,3,[4,5,6,7])
print(f"包含列表的元组：{mixed_tuple}")

# 可以修改嵌套的可变对象     (1, 2, 3, [4, 5, 6, 7, 10])
mixed_tuple[3].append(10)
print(mixed_tuple)

# -----------------------------------------------------------------
# 访问元组元素
# ------------------------------------------------------------------
# 方法1:索引访问
my_travel =('sanya','guilin','lijiang','kunming','wulumuqi','chengdu')
# 正向索引，从0开始
print(f"索引为1的元素：{my_travel[1]}")
# 负向索引，从-1开始
print(f"从索引为-1的元素：{my_travel[-1]}")

# 方法2：切片操作
my_numbers = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9)
#切片从2到索引3，不含4：(2, 3)
print(f"切片从2到索引3，不含4：{my_numbers[2:4]}")
# 从头到索引5，不含6：(0, 1, 2, 3, 4, 5)
print(f"从头到索引5，不含6：{my_numbers[:6]}")
# 从索引3到末尾：(5, 6, 7, 8, 9)
print(f"从索引3到末尾：{my_numbers[5:]}")
# 步长为2：(0, 2, 4, 6, 8)
print(f"步长为2：{my_numbers[::2]}")
# 反转：(9, 8, 7, 6, 5, 4, 3, 2, 1, 0)
print(f"反转：{my_numbers[::-1]}")

# 检查元素是否存在
# 使用 in 关键字
print(f"检查lijiang是否在元组中：{'lijiang' in my_travel }")
print(f"检查kunming是否在元组中：{'kunming' not in my_travel }")

# 检查多个元素
check_item = ('kunming','hanbao')
# False
print(all(item in my_travel for  item in check_item))
# True
print(any(item in my_travel for item in check_item))

# --------------------------------------------------------------------
# 元组操作
# --------------------------------------------------------------------
# 元组链接操作（+）
tuple_4 =(1,2,3,4,5,6)
tuple_5 =(7,8,9,10,11,12)
# 链接元组（创建新元组）
combined_tuple =tuple_4+tuple_5
# 链接元组，构建新元组：(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12),原来tuple_4:(1, 2, 3, 4, 5, 6),原来tuple_5:(7, 8, 9, 10, 11, 12)
print(f"链接元组，构建新元组：{combined_tuple},原来tuple_4:{tuple_4},原来tuple_5:{tuple_5}")
# 多元组链接（创建新元组）
# 多元组链接:(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12),原来tuple_4:(1, 2, 3, 4, 5, 6),原来tuple_5:(7, 8, 9, 10, 11, 12),原combined_tuple元组：(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12)
print(f"多元组链接:{tuple_4+tuple_5+combined_tuple},原来tuple_4:{tuple_4},原来tuple_5:{tuple_5},原combined_tuple元组：{combined_tuple}")

# ----------------------------------------------------------------------
# 重复操作
# ----------------------------------------------------------------------
repeated_tuple =tuple_4 * 3
# 重复元组：        重复元组：(1, 2, 3, 4, 5, 6, 1, 2, 3, 4, 5, 6, 1, 2, 3, 4, 5, 6)
print(f"重复元组：{repeated_tuple}")
# 可以与链接结合
combined_repeated_tuple = (0,) + repeated_tuple * 2 + (9,)
print(f"元组链接与拼接结合：{combined_repeated_tuple}")

# ----------------------------------------------------------------------
# 比较操作
# ----------------------------------------------------------------------
my_tuple_1=('wahaha','nongfushanquan','hongniu')
my_tuple_2=('wahaha','wanglaoji','hongniu')
my_tuple_3=(1,2,3)
my_tuple_4=('wahaha','nongfushanquan','hongniu')
# False
print(my_tuple_1 == my_tuple_2)
# False
print(my_tuple_1 == my_tuple_3)
# True
print(my_tuple_1 == my_tuple_4)
#True
print(my_tuple_1 < my_tuple_2)

# ----------------------------------------------------------------------------------------------
# 元组方法
# ----------------------------------------------------------------------------------------------
# 方法1：count()统计元组中元素出现的次数
my_count = (0, 1, 2, 3, 2, 5, 6, 1, 3, 3, 4, 7, 8, 9)
print(f"统计0出现的次数：{my_count.count(0)}\n统计1出现的次数:{my_count.count(1)}\n,统计2出现的次数：{my_count.count(2)}\n,统计3出现的次数:{my_count.count(3)}\n,统计4出现的次数：{my_count.count(4)}\n,统计5出现的次数：{my_count.count(5)}\n,统计6出现的次数：{my_count.count(6)}\n,统计7出现的次数：{my_count.count(7)}\n,统计8出现的次数：{my_count.count(8)}\n,统计9出现的次数：{my_count.count(9)}\n")
# 方法2：index()方法查找索引
my_fruits = ('apple', 'banana', 'orange', 'banana', 'grape')
# 查找第一个匹配项的索引
print(f"查找'banana'元素在元组中匹配的索引：{my_fruits.index('banana')}")
# 指定范围开始搜索，从索引2开始找
print(f"从索引2开始查找'banana'元素在元组中匹配的索引：{my_fruits.index('banana',2)}")
# 如果元素不存在，会报错
try:
    my_fruits.index('xiangjiao')
except ValueError as e:
    print(f"错误：{e}")

# -------------------------------------------------------------------------------------------
# 元组解包
# -------------------------------------------------------------------------------------------
# 基本解包
# 将元组的每个元素赋值给变量
point = (10,20,30)
x,y,z = point
print(f"元组基本解包：x = {x},y = {y},z ={z}")

# 交换两个变量的值（经典用法）
a,b = (1,2)
# 交换
a,b = b,a
print(f"交换两个变量的值，a：{a}-----b:{b}")

# 从函数返回中解包
def get_dimensions():
    return 100,50
width,height = get_dimensions()
print(f"宽：{width}------------高：{height}")
# --------------------------------------------------------------
# 扩展解包
# 使用 *收集剩余元素
my_numbers_2 =(0, 1, 7, 8, 9)
first,*middle,last =my_numbers_2
print(f"first:{first}-------middle:{middle},的类型为：{type(middle)}------last:{last}")

# 其他模式
first,*rest = my_numbers_2
print(f"first:{first}-----------rest:{rest}")

*start,middle,last = my_numbers_2
print(f"start:{start}----middle:{middle}--------last:{last}")

# 忽略某些元素（使用下划线）
first,_,third,*_ = my_numbers_2
print(f"first:{first}------------third:{third}")
#
# ----------------------------------------------------------
# 嵌套解包
nested_tuple_2 = ((1,2),(3,4),(5,6),(7,8))
# 方法1：两层解包
for x,y in nested_tuple_2:
    print(f"x:{x}----------y:{y}")

# 方法2：完全解包
(a,b),(c,d),(e,f),(g,h) = nested_tuple_2
print(f"a={a},b={b},c={c},d={d},e={e},f={f},g={g},h={h}")

# 方法3：复杂嵌套解包
complex_tuple =(1, (2, 3), 4, (5, 6, 7))
(first,(second,third),forth,(eight,nine,seven)) = complex_tuple
print(f"first:{first},second={second},third={third},forth={forth},eight={eight},nine={nine},seven={seven}")

# -----------------------------------------------------------------------------------------------------------------
# 元素与列表的性能对比
# -----------------------------------------------------------------------------------------------------------------
# 性能比较
import time
import sys

# 创建内存和速度比较
size =10000000
# 创建 列表
start = time.time()
list_obj = [i for i in range(size)]
last_time =time.time()-start

# 创建元组
start_yuanzu = time.time()
tuple_yuanzu = tuple(i for i in range(size))
last_time_yuanzu = time.time()-start_yuanzu
print(f"创建{size:,}个元素:列表耗时:{last_time:.4f}秒,元组耗时:{last_time_yuanzu:.4f}秒")
# ------------------------------------------------------------------------------
# 内存占用
print(f"\n内存占用:")
print(f"列表:{sys.getsizeof(list_obj):,}个字节,元组:{sys.getsizeof(tuple_yuanzu):,}个字节")
# ------------------------------------------------------------------------------
# 访问速度比较
start_list = time.time()
for i in list_obj:
    _ = list_obj[i]
finate_list_time = time.time() - start_list

start_yuanzu = time.time()
for i in tuple_yuanzu:
    _ = tuple_yuanzu[i]
finite_yuanzu_time = time.time()-start_yuanzu

print(f"\n访问速度: 列表访问耗时:{finite_yuanzu_time:.4f}秒,元组访问耗时:{finite_yuanzu_time:.4f}秒")
# -------------------------------------------------------------------------------
# 使用元组场景总结
# -------------------------------------------------------------------------------
# 场景1.数据不应该被修改(配置文件 \ 常量)
CONSTANTS = (3.14159, 2.71828, 1.61803)
DATABASE_CONFIG = ('localhost', 3306, 'my_database', 'user')

# 场景2. 字典的键（需要不可变类型）
locations = {
    (40.7128, -74.0060): "New York",
    (51.5074, -0.1278): "London",
    (35.6895, 139.6917): "Tokyo"
}

# 场景3. 函数返回多个值
def get_statistics(numbers):
    return min(numbers), max(numbers), sum(numbers) / len(numbers)

# 场景4. 保证数据完整性（不会被意外修改）
def process_data(data):
    # 将输入数据转换为元组，防止被修改
    immutable_data = tuple(data)
    # ... 处理数据 ...
    return immutable_data

# 使用列表的场景：
# 1. 需要频繁修改的数据
# 2. 需要排序、添加、删除等操作
# 3. 数据集合大小不确定

# -----------------------------------------------------------------------------------
#命名元组的优势
# -----------------------------------------------------------------------------------
from  collections import namedtuple
# 对比普通元和命名元组
# 普通元组
student_1 = ('张三',20,85.5,'计算机科学')
print(f"成绩：{student_1[2]}")

# 命名元组
Student =namedtuple('student',['name','age','score','major'])
student_2 = Student('李四',25,98,'通信工程')
print(f"学生成绩：{student_2.score}")

# 转换为字典
student_2_dict = student_2._asdict()
print(f"转换为字典：{student_2_dict}")

# 替换普通字段(其实是创建新的实例)
student_3 = student_2._replace(age=30,score=100,major='历史教育学')
print(f"替换字段后：{student_3}")

# 默认值
StudentWithDefault = namedtuple('StudentWithDefault',['name','age','score','major'],defaults=['未知','未知','未知'])
student_4 = StudentWithDefault('Mayer')
print(student_4)

# ---------------------------------------------------------------------------------------
# 实际应用场景
# ---------------------------------------------------------------------------------------
# 函数返回多个数值

def analysize_numbers(numbers):
    if not numbers:
        return None

    return (
        len(numbers),
        sum(numbers),
        sum(numbers)/len(numbers),
        min(numbers),
        max(numbers)
    )
data =[10,20,50,40,60,100,30,80]
stas = analysize_numbers(data)
print(f"统计结果：数量：{stas[0]},总量：{stas[1]},平均：{stas[2]},最小：{stas[3]},最大：{stas[4]}")

# 使用解包
count,total,avg,min_val,max_val =analysize_numbers(data)
print(f"解包：数量：{count},总量：{total},平均：{avg},最小：{min_val},最大：{max_val}")

# --------------------------------------------------------------------------------------
# 字典键（坐标、复合键盘）
# --------------------------------------------------------------------------------------
# 使用元组作为字典键盘
game_board ={}
game_board[(0,0)] ='x'
game_board[(1,1)] ='o'
game_board[(2,2)] ='x'
# o
print(game_board[1,1])

# 复合键
people ={
    ('张','三'):{'age':25,'city':'北京'},
    ('李','四'):{'age':30,'city':'上海'},
    ('王','五'):{'age':35,'city':'郑州'}
}
# {'age': 25, 'city': '北京'}
print(people[('张','三')])

# ---------------------------------------------------------------
# 数据库记录表展示
# ---------------------------------------------------------------
# 模拟从数据库获取的数据
database_records = [
    (1, '张三', 25, '北京', 'engineer'),
    (2, '李四', 30, '上海', 'manager'),
    (3, '王五', 28, '广州', 'designer')
]
# 定义字段顺序
FIELDS = ('id','name','age','city','job')
















































































































































































































































