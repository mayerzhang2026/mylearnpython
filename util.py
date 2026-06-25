import random
from datetime import datetime
import pytz

from zidian import person

# ---------------------------------------
# 计算北京时间  pytz
# --------------------------------------
# 1.获取一个有时区信息的UTC时间
utc_now = datetime.now(pytz.utc)
print(utc_now)
# 2.定义北京时区
beijing_tz =pytz.timezone('Asia/Shanghai')
# 3.转换为北京时间
beijing_now = utc_now.astimezone(beijing_tz)
# 4.格式化输出
beijing_time_str = beijing_now.strftime("%Y-%m-%d %H:%M:%S")
print(f"北京时间(pytz库),{beijing_time_str}")

# ----------------------------------------------------
# 元组的工厂函数  namedtuple
# ----------------------------------------------------
# namedtuple 是 Python collections 模块中的一个工厂函数，用于创建一个带有字段名的轻量级元组子类。你可以把它理解为“可命名的元组”或一个“简易的类”。
# 它的核心价值在于：让你的元组数据变得“可自解释”。用索引访问数据（如data[1]）不清晰，而用名称（如data.age）则一目了然，同时保持元组的内存效率和不可变性。
from collections import namedtuple
# 1.定义一个namedtuple类型 ，格式：namedtuple('类型名', ['字段名1', '字段名2', ...])
Person  = namedtuple('Person',['name','age','job'])
# 2.创建一个实例
alice = Person('Alice',30,'Egineer')
bob = Person(name = 'Bob',age= 30,job= 'Egineer')
# 3.访问数据
print(alice.name)
print(alice[0])
print(bob.name)

# --------------------------------------------------
# -------------------------------------------------
# 1. _make()：通过可迭代对象（如列表）快速创建实例
data_list = ['Charlie', 35, 'Manager']
charlie = Person._make(data_list)

# 2. _asdict()：转换为 OrderedDict（Python 3.7+ 后是普通 dict）
print(charlie._asdict())
print(type(charlie._asdict()))

# 3. _replace()：创建一个新实例，并替换指定字段（因为不可变，所以是创建新的）
charlie_new = charlie._replace(age=36, job='Director')
print(charlie_new) # 输出: Person(name='Charlie', age=36, job='Director')

# 4. _fields：查看所有字段名
print(Person._fields) # 输出: ('name', 'age', 'job')

# 5. 字段默认值（Python 3.7+）
# 使用 defaults 参数为靠后的字段设置默认值
PersonWithDefaults = namedtuple('PersonWithDefaults', ['name', 'age', 'job'], defaults=['Unemployed'])
p = PersonWithDefaults('David', 40)
print(p) # 输出: PersonWithDefaults(name='David', age=40, job='Unemployed')

# -----------------------------------------------------------------
# zip()函数
# -----------------------------------------------------------------
# zip() 是 Python 的内置函数，用于将多个可迭代对象的对应元素打包在一起。
# #基本语法：   zip(iterable1, iterable2, ...)

# 可视化理解
# FIELDS  = ['姓名',   '年龄',   '城市',   '职业']
#            ↑         ↑         ↑         ↑
# record  = ['张三',   30,       '北京',   '工程师']
#            ↓         ↓         ↓         ↓
# 结果     = [('姓名','张三'), ('年龄',30), ('城市','北京'), ('职业','工程师')]

# demo
FIELDS = ['姓名', '年龄', '城市', '职业']
record = ['张三', 30, '北京', '工程师']
# 使用 zip 将两个列表对应位置元素配对
paired = zip(FIELDS,record)
# 转换为列表查看  # <zip object at 0x...> - 这是一个迭代器 zip返回的是一个迭代器
print(f"转换为列表：{list(paired)},paired的类型为{type(paired)}")
# -------------------------------------------------
# 场景1：创建字典（最常用）
# 将字段名和值组合成字典
person_dict = dict(zip(FIELDS,record))
print(f"转换为字典：{person_dict}")
# -------------------------------------------------
# 场景2：数据库查询结果处理
# 模拟从数据库查询的结果
cursor_description =[('id',),('name',),('age',),('email',)]
row_data = ((1,'Alice','25','aliece@example.com'),(2,'Bob','35','Bob@example.com'),(3,'Tom','41','Tom@example.com'),(4,'Mayer','36','Mayer@example.com'))
field_name =[desc[0] for desc in cursor_description]
# 等价于以下内容:
# for desc in cursor_description:
#     print(f"{desc[0]}------{type(desc)}")
for item in row_data:
    row_dict = dict(zip(field_name,item))
    print(f"数据库查询结果：{row_dict}")
# -------------------------------------------------
# 场景3：CSV 文件处理

import csv
# 打开文件：open('data.csv', 'r', encoding='utf-8') 以只读模式、UTF-8编码打开当前目录下的 data.csv 文件，确保中文不会乱码。
with open('E:\pythonfile\学习.csv','r',encoding='utf-8') as f:
    # 创建读取器：csv.reader(f) 创建一个CSV读取器对象，它会自动按行、按逗号分割文件内容
    reader = csv.reader(f)
    # 提取表头：headers = next(reader) 读取第一行（即列标题），并让读取器指针移动到第二行
    headers = next(reader)
    print(f"字段名：{headers}")
    # for row in reader: 会依次读取剩下的每一行数据。第一次循环，row 为 ['张三', '30', '北京']；第二次循环，row 为 ['李四', '25', '上海']
    for row in reader:
        person = dict(zip(headers,row))
        print(person)
# --------------------------------------------------------------------------------------------------------------------------------------------------------------
# headers = next(reader)
# 它执行了一个“读取下一行并移动指针”的复合操作：
# next() 函数会从 reader 这个迭代器中取出下一行数据。
# 由于 reader 刚被创建，指针在文件开头，所以这“下一行”就是CSV文件的第一行。
# 这一行通常就是列标题（如 name, age, city）。
# 同时，执行后，文件指针会移动到第二行，后续的 for row in reader: 循环将从第二行（第一条实际数据）开始读取。
# 核心在于 csv.reader() 对象是一个迭代器。你可以把它想象成一叠排队等待处理的卡片（每一行就是一张卡片）。next() 的作用就是“取走最前面那张卡片”。
# --------------------------------------------------------------------------------------------------------------------------------------------------------------
# 代码执行前后，reader 对象内部指针的位置变化如下表所示：
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------
#           代码执行步骤	                      reader 内部指针位置（即将读取的行）	         headers 变量的值	                               说明
#    reader = csv.reader(f) 创建后	             第1行 (name,age,city)	                    (尚未赋值)	                        迭代器准备就绪，指向文件开头。
#   执行 headers = next(reader) 后	             第2行 (张三,30,北京)	                  ['name', 'age', 'city']        	       取走并保存了第1行，指针自然移动到第2行。
#   开始 for row in reader: 循环	                 从第2行开始，依次第3行...	               (已赋值，循环中不再改变)	                  循环将从当前指针位置（第2行）开始读取。
# --------------------------------------------------------------------------------------------------------------------------------------------------------------

# 场景4：多列表同时遍历
names = ['张三', '李四', '王五']
scores = [85, 92, 78]
subjects = ['数学', '英语', '语文']
# 同时遍历多个列表
for name,score,subject in zip(names,scores,subjects):
    print(f"{name}的{subject}学科的成绩为：{score}")

# --------------------------------------------------------------
# zip()不同类型和长度的处理
# --------------------------------------------------------------
# 1.不同长度的可迭代对象
# zip 以最短的长度为准
list1 = [1, 2, 3, 4, 5]
list2 = ['a', 'b', 'c']
# [(1, 'a'), (2, 'b'), (3, 'c')]
result =list(zip(list1,list2))
print(result)

# 使用 zip_longest 处理不等长情况
from itertools import zip_longest

list1 = [1, 2, 3]
list2 = ['a', 'b', 'c', 'd', 'e']
# 用 None 填充较短的部分    [(1, 'a'), (2, 'b'), (3, 'c'), (None, 'd'), (None, 'e')]
result_2 = list(zip_longest(list1,list2))
print(result_2)
# 自定义填充值        [(1, 'a'), (2, 'b'), (3, 'c'), ('-', 'd'), ('-', 'e')]
result_3 = list(zip_longest(list1,list2,fillvalue='-'))
print(result_3)
# ----------------------------------------------------------------
# 不同类型组合
# zip 可以组合任何可迭代对象
# ----------------------------------------------------------------
# 列表 + 元组      [(1, 'a'), (2, 'b'), (3, 'c'), (4, 'd'), (5, 'e')]
result_4 = list(zip([1,2,3,4,5],('a','b','c','d','e')))
print(result_4)

# 字符串 + 范围   [('A', 0), ('B', 1), ('C', 2)]
result_5 = list(zip("ABCd",range(3)))
print(result_5)

# 字典（注意：字典默认迭代的是键）   [('a', 10), ('b', 20)]
result_6 = list(zip({'a':1,'b':2,'c':3},[10,20]))
print(result_6)

# ---------------------------------------------------------------
# *zipped 中的 * 是 Python 中的解包操作符
# --------------------------------------------------------------
# 步骤1: zipped = [('a', 1), ('b', 2), ('c', 3)]

# 步骤2: *zipped 解包为：
# ('a', 1), ('b', 2), ('c', 3)

# 步骤3: zip(('a', 1), ('b', 2), ('c', 3))
# zip函数会从每个参数中取第一个元素组成第一个元组
# ('a', 'b', 'c')
# 然后取每个参数的第二个元素组成第二个元组
# (1, 2, 3)

# 步骤4: letters, numbers = 赋值
# --------------------------------------------------------------
# 将多个列表组合成元组的列表
list1 = [1, 2, 3]
list2 = ['a', 'b', 'c']
zipped = zip(list1, list2)
print(list(zipped))  # [(1, 'a'), (2, 'b'), (3, 'c')]

#  *  用于解包可迭代对象：
# 基本示例
numbers = [1, 2, 3]
print(*numbers)  # 相当于 print(1, 2, 3)

# --------------------------------------------------------------
# *zipped 在 zip() 中的具体作用
# 原始数据
letters = ['a','b','c','d','e']
numbers = [1,2,3,4,5]

# 压缩
zipped = list(zip(letters,numbers))
print(f"压缩后的数据：{zipped}")

# 解压缩还原
unzipped_letters,unzip_numbers = zip(*zipped)
print(f"解压缩后的数据：{unzipped_letters},{unzip_numbers}")

# -------------------------------------------------------------
# *zipped 实际应用举例
# 示例1：分离坐标
my_point =[(1,2),(3,4),(5,6),(7,8)]
x_coords,y_coords = zip(*my_point)
print(f"分离坐标后的值分别为：x:{x_coords},y:{y_coords}")

# 示例2：转置矩阵  [(1, 4, 7), (2, 5, 8), (3, 6, 9)]
my_matrix = [[1,2,3],[4,5,6],[7,8,9]]
my_transpose =list(zip(*my_matrix))
print(f"{my_transpose}----{type(my_transpose)}")

# ------------------------------------------------------------
# 数据分离
my_data = [('Alice', 25, 'NYC'),
        ('Bob', 30, 'Boston'),
        ('Charlie', 35, 'Chicago')]
names,ages,cities = zip(*my_data)
# # 1. 返回的是元组，不是列表 <class 'tuple'>
print(f"names:{names},其类型为：{type(names)};ages:{ages},其类型为：{type(ages)};cities:{cities},其类型为：{type(cities)}")
# 如果需要列表，通过list()转换  <class 'list'>;
names_list = list(names)
ages_list = list(ages)
cities_list = list(cities)
print(f"names:{names_list},其类型为：{type(names_list)};ages:{ages_list},其类型为：{type(ages_list)};cities:{cities_list},其类型为：{type(cities_list)}")

# ---------------------------------------------------------
#并行排序
# ---------------------------------------------------------
my_names = ['张三', '李四', '王五']
my_scores = [85, 92, 78]
# 按照成绩排序，同时保持姓名和成绩的对应关系
sorted_pairs = sorted(zip(my_scores,my_names),reverse=True)
sorted_scores,sorted_names =zip(*sorted_pairs)
print(f"按照成绩排序后：{sorted_scores},相对应的姓名关联关系：{sorted_names}")

# --------------------------------------------------------
# 创建结构化数据类
# -------------------------------------------------------

from dataclasses import dataclass
from typing import List

@dataclass

class user:
    name:str
    age:int








# -----------------------------------------------------
# fields()
# 是一个函数调用，通常用于获取类 Parent 的字段信息。这里假设 fields 是来自某个库的函数，比如 Python 标准库中的 dataclasses 模块，或者第三方库 attrs.
"""
语法：
from dataclasses import fields
fields(class_or_instance)
class_or_instance：一个数据类（或者数据类的实例）
返回一个由 Field 对象组成的元组，每个 Field 对象描述了数据类中的一个字段。如果传递的类不是一个数据类，则抛出 TypeError。
"""
# -----------------------------------------------------
# 示例1.
from dataclasses import dataclass,fields

@dataclass
class Parent:
    name:str
    age:int

# 获取parent类的字段信息
f = fields(Parent)
"""
每个 Field 对象包含以下属性（常见）：
name：字段名称（字符串）。
type：字段的类型注解（可能为空）。
default：字段的默认值（如果没有默认值，则是 dataclasses.MISSING）。
default_factory：用于生成默认值的工厂函数（如果没有，则是 dataclasses.MISSING）。
还有其他属性，如 init、repr、hash 等，取决于数据类的定义。
"""
print(f)
for field in fields(Parent):
    print(f"field:{field}-----------{field.name}---------{field.default}")






# ----------------------------------------------------------------------
# lambda 是 Python 中的 匿名函数，也称为 lambda 表达式。它用于创建小型、一次性的函数
# ----------------------------------------------------------------------
"""
基本语法
python
lambda 参数: 表达式

等价于：

python
def 函数名(参数):
    return 表达式

示例1：
from dataclasses import dataclass, field

@dataclass
class User:
    email: str = field(default_factory=lambda: "user@example.com")

-------------------------------------------
lambda: "user@example.com" 创建一个无参数的函数
这个函数被调用时返回 "user@example.com"
default_factory 需要一个函数作为参数，而不是一个值
每次创建 User 实例时，如果没有提供 email 参数，就会调用这个 lambda 函数
------------------------------------------------------------
"""
# 示例1：
# 普通函数
def add_one(x):
    return  x +1
# lambda 函数
add_one_lambda = lambda x : x+1

print(f"普通函数：{add_one(5)}，lambda函数：{add_one_lambda(5)}")
# -------------------------------------------------------------
# 示例2：无参数的lambda
# 普通函数
def get_default_email():
    return "user@example.com"

# lambda函数
get_default_email_lambda = lambda :"user@example.com"
print(f"普通函数：{get_default_email()}，lambda函数：{get_default_email_lambda()}")

# 示例3：多参数的lambda函数
# 普通函数
def multiply(x,y):
    return x * y

# lambda函数
multiply_lambda = lambda x,y : x * y
print(f"普通函数：{multiply(3,5)},lambda函数：{multiply_lambda(3,5)}")
# ------------------------------------------------------------------
# 在default_factory中的应用场景
# 场景1：动态默认值






"""
str(uuid.uuid4())
uuid.uuid4()
uuid4() 是 UUID 模块中的一个函数，用于生成随机UUID（版本4）
它会产生一个类似这样的UUID对象：UUID('12345678-1234-4abc-9abc-123456789abc')
版本4 UUID 是完全随机生成的，最常用

str()
将UUID对象转换为字符串格式
例如：'12345678-1234-4abc-9abc-123456789abc'

应用场景
数据库主键：替代自增ID
唯一标识符：文件命名、会话ID、订单号等
分布式系统：确保全局唯一性

"""
# uuid用法示例：
import uuid

# 生成UUID
uuid_obj = uuid.uuid4()
print(f"UUID对象:{uuid_obj}")
# 转换为字符串
uuid_str = str(uuid.uuid4())
print(f"UUID字符串：{uuid_str}")

# ---------------------------------------
# factory_default
"""
在Python的dataclasses模块中，field函数有一个default_factory参数，用于指定一个可调用对象，该对象在创建数据类实例时被调用，以生成该字段的默认值。
default_factory必须是一个可调用对象（即函数、类等），它会在每次创建数据类实例时被调用，以生成一个新的默认值。
使用default_factory可以避免可变默认值的问题（例如，使用default=[]会导致所有实例共享同一个列表）。
"""
from dataclasses import dataclass,field
from typing import List

@dataclass
class Example:
    # 使用default_factory来生成一个默认的空列表
    items:List[int] = field(default_factory=list)
    # 使用default_factory来生成一个默认的字典
    config:dict = field(default_factory=dict)

# 创建实例时，如果没有提供items和config，将使用default_factory生成默认值
obj = Example()
print(f"{obj.items}-----------{obj.config}")

# 示例2
from dataclasses import dataclass
from typing import List

@dataclass
class BadUser:
    # # 危险！所有实例会共享同一个列表
    items:List[str] =field(default_factory=list)

user_1 = BadUser()
user_2 = BadUser()
user_1.items.append('item1')
print(user_1.items)
print(user_2.items)
# ------------------------------------------------------------------------
# 示例3：
from dataclasses import dataclass, field
from typing import List

@dataclass
class User:
    name: str
    items: List[str] = field(default_factory=list)  # 每次创建新实例时都会调用 list()
    settings: dict = field(default_factory=dict)
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())

user_3 = User("Alice")
user_4 = User("Bob")
user_3.items.append('item1')
print(f"{user_3}----------{user_4}")
# -----------------------------------------------------------------------------
# default_factory 的工作原理
#本质上，default_factory 是一个无参数的可调对象，dataclass在创建实例时会执行：
"""
if value_not_provided:
    field_value = default_factory()  # 调用工厂函数
"""
# ------------------------------------
# 何时使用 default vs default_factory
from dataclasses import dataclass,field
from typing import List

@dataclass
class Example:
    # 简单不可变值用default
    version:int = 1
    name:str = "unnamed"

    # 可变值（list, dict, set）用 default_factory
    items:List[str] =field(default_factory=list)
    config:dict[str] = field(default_factory=dict)

    # 动态默认值用 default_factory
    created_at:str = field(default_factory=lambda :datetime.now().isoformat())

    # 复杂对象的创建
    # connection: Connection = field(default_factory=DatabaseConnection)

# --------------------------------------------------------------------------
#自定义default_factory函数
"""
default_factory 是一个工厂函数，每次创建实例时都会调用它来生成默认值
解决共享可变对象问题：对于列表、字典等可变对象，必须使用 default_factory
支持动态默认值：可以生成基于时间、随机数等的动态默认值
保持实例独立性：确保每个实例都有自己独立的默认对象副本
记住这个简单的规则：
如果是不可变的基本类型（int, str, tuple），用 default
如果是可变类型（list, dict, set）或需要动态生成的值，用 default_factory

"""
from dataclasses import dataclass,field
import uuid
from datetime import datetime

def generate_id() -> str :
    return str(uuid.uuid4())

def get_current_time() -> str:
    return datetime.now().isoformat()

@dataclass
class Order:
    order_id:str = field(default_factory=generate_id)
    create_at:str = field(default_factory=get_current_time)
    items :List[str] = field(default_factory=list)
# 自动生成ID和时间戳
my_order = Order()
# Order(order_id='d9423ce5-351c-46cd-b808-f1fa44abf116', create_at='2025-12-21T13:57:04.187608', items=[])
print(my_order)

# ----------------------------------------------------------
"""
default_factory 必须是一个无参数的可调用对象。因为它在被调用时不会传递任何参数。
在 defaultdict 中，default_factory 在键不存在时被调用，且只调用一次（为该键设置默认值）。
在 dataclasses 中，default_factory 在创建实例时，如果该字段没有提供值，则被调用。
因此，你可以根据需求灵活地传递任何可调用对象给 default_factory。

"""
# default_factory 参数可以赋值为任何无参数的可调用对象,可赋值的类型为：
# 类型1：内置类型的构造函数

from dataclasses import dataclass,field
from typing import List,Dict,Set

@dataclass
class Examle_My:
    # 列表
    items:List[str] = field(default_factory=list)
    """
       config: Dict[str, any]
       config - 变量名 : - 表示类型注解
       Dict[str, any] - 一个字典，其中：键(key) 都是字符串 (str),值(value) 可以是任意类型 (any)
       """
    # 字典
    config:Dict[str,any] = field(default_factory=dict)
    # 集合
    tags:set[str] = field(default_factory=set)
    #  元组（注意：元组是不可变的，但也可以使用）
    coordinates:tuple = field(default_factory=tuple)

my_example_3 = Examle_My()
# Examle_My(items=[], config={}, tags=set(), coordinates=())
print(f"创建myexample:{my_example_3}")
# --------------------------------------------------------------------
# 类型2：自定义函数（普通函数）
from dataclasses import dataclass,field
import uuid
import datetime

def generate_uuid() -> str:
    return str(uuid.uuid4())

def get_current_timestamp() -> str:
    return datetime.datetime.now().isoformat()

def create_default_settings() -> dict:
    return {"theme":"dark","language":"en"}

@dataclass
class Model:
    id:str = field(default_factory=generate_id)
    created_at:str = field(default_factory=get_current_timestamp)
    settings:dict = field(default_factory=create_default_settings)

my_model = Model()
my_model_2 = Model(1,'2025-12-09',{"城市":'bj','金额':130})
my_model_3 =Model()
# my_model：Model(id='78b45b76-ac6c-4415-89e8-921629ad7c18', created_at='2025-12-21T14:26:25.047580', settings={'theme': 'dark', 'language': 'en'}),
# my_model_2:Model(id=1, created_at='2025-12-09', settings={'城市': 'bj', '金额': 130})
# my_model_3:Model(id='1c3bf483-673d-4f20-aab6-e40bd53c222a', created_at='2025-12-21T14:26:25.047601', settings={'theme': 'dark', 'language': 'en'})
print(f"自定义函数my_model：{my_model}, my_model_2:{my_model_2} ,my_model_3:{my_model_3}")
# ---------------------------------------------------------------------------------------
# 类型3：Lambda 表达式

@dataclass
class Mylambda:
    # 简单lambda
    empty_list:list = field(default_factory=lambda : [])
    # 带逻辑的lambda
    timestamp:str = field(default_factory=lambda : datetime.datetime.now().isoformat())
    """
    注意：default_factory 必须是一个无参数的函数（或可调用对象） ,带参数的lambda会报错。
    # timestamp2:str = field(default_factory=lambda x : x+2)
    """
    # 使用外部变量的lambda（闭包）
    default_time:str = field(default_factory=lambda :f"user_{random.randint(1000,9999)}")

my_lambda = Mylambda()
print(my_lambda)

# -------------------------------------------------------------------------------------
# 类型4：类/对象的构造方法

from dataclasses import dataclass,field
from collections import defaultdict,Counter
from pathlib import Path

@dataclass
class MyConstructor:
    # 使用其他类的构造函数
    my_path:Path = field(default_factory=Path)
    # 计数器
    mystats:Counter = field(default_factory=Counter)
    # 嵌套的defaultdict
    # nested_dict: dict = field(
    #     default_factory=lambda: defaultdict(list)
    # )

    # 自定义类的实例
    # logger: Logger = field(default_factory=Logger)

my_constructor = MyConstructor()
print(f"{my_constructor.my_path}-------------{my_constructor.mystats}")

# 自定义参数创建
my_constructor_2 = MyConstructor(my_path = Path("/usr/local/bin"))
print(f"{my_constructor_2.my_path}-------------{my_constructor_2.mystats}")



























