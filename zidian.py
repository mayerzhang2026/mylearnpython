# alien_0 ={'color':'green','points':5}
# print(alien_0['color'])
# print(alien_0['points'])
from ctypes.wintypes import tagPOINT
from zipfile import compressor_names

from learnpython.function import server, response

# new_point = alien_0['points']
# print(f"You just earned {new_point} points!")

# alien_0['x_position'] = 0
# alien_0['y_position'] = 25
# print(alien_0)

# 修改字典的值
# alien_0 ={'color':'green'}
# print(f"The alien is now{alien_0['color']}")
# alien_0 ={'color':'yellow'}
# print(f"The alien is now {alien_0['color']}")


# alien_0 ={'x_position':0,'y_position':25,'speed':'medium'}
# print(f"Original position:{alien_0['x_position']}")
# if alien_0['speed'] =='slow':
#     x_increment = 1
# elif alien_0['speed'] =='medium':
#     x_increment =2
# else:
#     x_increment = 3
# alien_0['x_position'] = alien_0['x_position'] + x_increment
# print(f"New position {alien_0['x_position']}")

# 删除字典中的键值对
# alien_0 = {'color':'green','points':5}
# print(alien_0)
# del alien_0['points']
# print(alien_0)

# 由类似的对象组成的字典
# favorite_laguages ={
#     'jen':'python',
#     'sarah':'C',
#     'edward':'rust',
#     'phil':'python'
#     }
# language = favorite_laguages['sarah'].title()
# print(f"Sarah's favorite language is {language}")

# 使用get()来访问值
# alien_0 = {'color':'green','speed':'slow'}
# # print(alien_0['point'])
# point_value = alien_0.get('point','No point value assigned.')
# print(point_value)

# mayer ={
#     'first_name':'Mayer',
#     'last_name':'zhang',
#     'age':35,
#     'major':'communication',
#     'city':'bj'
# }
# print(mayer['first_name'])
# print(mayer['last_name'])
# print(mayer['age'])
# print(mayer['major'])
# print(mayer['city'])
#
#
# print(mayer.get('first_name'))
# print(mayer.get('last_name'))
# print(mayer.get('age'))
# print(mayer.get('major'))
# print(mayer.get('city'))


# 字典的基本特征
# 1. 键值对结构：{key: value}
# 2. 键必须是不可变类型（字符串、数字、元组）
# 3. 值可以是任意类型
# 4. Python 3.7+ 中字典保持插入顺序
# -----------------------------------------------
# 定义字典的方法

# 方法1：使用花括号
alien_0 ={'color':'green','points':5}
person = {'name': '张三', 'age': 25, 'city': '北京'}
print(f"使用花括号创建字典：{person}")

# 方法2：使用dict（）构造函数
person = dict(name='张三', age=25, city='北京')
print(f"使用dict()构造函数创建字典：{person}")

# 方法3：通过键值对列表创建
person = dict([('name','张三'),('age',25),('city','北京')])
print(f"键值对列表创建字典：{person}")
# 使用字典推导式创建字典
squares = {x: x **2 for  x in range(1,6)}
print(f"使用字典推导式创建字典：{squares}")

# 空字典的定义
# -------------------------------------------------
# 使用花括号
empty_dict1 = {}
print(f"使用花括号构造空字典：{empty_dict1}")
# 使用dict()构造函数
empty_dict2 = dict()
print(f"使用构造函数构造空字典:{empty_dict2}")


# 获取字典中的值
# -------------------------------------------------
# 方法1：直接通过键访问
print(alien_0['color'])
print(alien_0['points'])
print(person['name'])

# 方法2： 使用get（）方法获取
point_value = alien_0.get('color')
person_name = person.get('name')
print(f"使用get（）方法获取值：{point_value}")
print(f"使用get()方法获取值：{person_name}")

# 方法3：获取不存在的键
person_name = person.get('point','No point value assigned.')
print(f"获取不存在的键值：{person_name}")

#
# ----------------------------------------------------------

# 将获取到键对应的值赋给一个变量
new_point = alien_0['points']
print(f"You just earned {new_point} points!")

# 为字典中添加键值对
alien_0['x_position'] = 0
alien_0['y_position'] = 25
print(alien_0)

# 获取字典中所有的键、值及键值对
# ----------------------------------------------------------
student ={'name':'mayer','age':20,'major':'communication','city':'北京'}
# 获取所有键，使用keys()方法获取dict_keys对象
keys = student.keys()
print(f"获取字典中所有的键：{keys}")
print(f"获取字典中所有的键，以列表的形式：{list(keys)}")

# 获取字典中所有键对应的值,使用values()方法
values = student.values()
print(f"获取字典中所有键对应的值：{values}")
print(f"获取字典中所有键对应的值，以列表形式展示：{list(values)}")

# 获取字典中所有的键值对，使用items()方法
items = student.items()
print(f"获取字典中所有的键值对：{items}")
print(f"获取字典中所有的键值对，以列表的形式展示{list(items)}")

# 遍历字典
# ----------------------------------------------------------
student_2 ={'name':'zhongmin','age':45,'major':'cs','city':'上海'}

# 方法1.遍历键（显像）
for key in student_2.keys():
    print(f"遍历键：{key},键所对应的值为：{student_2[key]}")
    print(f"遍历键；{key},键所对应的值，通过get()方法获取：{student_2.get(key)}")

# 方法2：遍历键
for okey in student_2:
    print(f"遍历键：{okey}")

# 方法3：遍历值
for ovlue in student_2.values():
    print(f"遍历字典中键对应的值：{ovlue}")

# 方法4：遍历键值对
for okey,ovlue in student_2.items():
    print(f"遍历字典中的键值对：{okey}----对应的值为：{ovlue}")

# 添加修改字典元素
# --------------------------------------------------------------
# --------------------------------------------------------------
# 添加新元素
animal = {}
# 方法1：直接赋值添加
animal['class'] = 'cat'
animal['age'] = 5
animal['color'] ='black'
animal['favorite_food'] = 'gouliang'
print(f"直接赋值添加字典元素：{animal}")

# 方法2：使用update()方法添加多个元素
animal.update({'city':'北京','zhuren':'zhongmin'})
print(f"使用update()方法添加后字典的值为：{animal}")

# 方法3：使用setdefault()方法添加
# 如果键在字典中不存在，则添加
animal.setdefault('salary',10000)
print(f"使用setdefault()方法添加:{animal}")
# 如果键在字典中已存在，则不会修改字典的值
animal.setdefault('age',15)
print(f"测试通过setdefault()方法是否能修改字典中已存在键的值：{animal['age']}")

# 修改字典中的元素
# ----------------------------------------------------------------------
#方法1： 直接赋值修改
student_2['age'] = 15
print(f"通过直接赋值修改字典中的值：{student_2}")

# 方法2： 使用update()修改多个值
student_2.update({'name':'Mayer','major':'communication','age':35})
print(f"使用update()修改name 和age ,修改后student_2字典：{student_2}")


#合并字典
# -----------------------------------------------------------------------
student_1 ={'name':'zhongmin','age':45,'major':'cs','city':'上海'}
student_3= {'base':'河南省','country':'中国','college':'East China Normal University'}
# 方法1：使用update（），该方法会修改原字典
student_3.update(student_1)
print(f"student_3修改合并_1后的字典:{student_3},\n合并前student_1字典为：{student_1}")

# 方法2：使用**运算符
merged_student = {**student_1,**student_3}
print(f"使用**运算符合并字典后：{merged_student}")

# 方法3：使用 | 运算符
merged_student_1 =student_1 | student_3
print(f"使用 | 运算符合并后的字典：{merged_student_1}")

# 删除字典元素
# ------------------------------------------------------------------------
# 删除单个字典元素
# 方法1：使用del语句
del merged_student_1['country']
print(f"使用del删除字典中的某个字段之后：{merged_student_1}")

# 方法2：使用pop()方法  （返回被删除的值）
college_pop = merged_student.pop('college')
print(f"使用pop()方法删除字典某个元素返回的值：{college_pop}")
print(f"使用pop()方法删除字典某个元素之后，字典变为：{merged_student}")

# 方法3：使用pop()方法并设置默认值,避免出现字典中无该键出现keyerror错误
score_pop = merged_student.pop('score',0)
print(f"使用pop()方法删除字典中某个元素后的返回值：{score_pop}")

# 方法4：使用popitem()删除最后插入的键值对
last_item = merged_student.popitem()
print(f"使用popitem()删除最后插入的键值对,返回的键值对：{last_item},删除后字典为：{merged_student}")

# 清空字典
# ---------------------------------------------------------------------------
# 清空字典中所有的元素
merged_student.clear()
print(f"清空merged_student 字典后，字典变为：{merged_student}")

# 注意;clear()和重新赋值的区别
merged_student_1  = merged_student
print(f"赋值与清空的区别:{merged_student_1}-------------{merged_student}")


# 使用get（）方法访问值
# ------------------------------------------------------------------------------
# 1.get()方法的基本用法
alien_0 = {'color':'green','speed':'slow'}
# 1）访问字典中某一个键关联的值
print(alien_0['color'])

#2）使用get（）方法访问
print(f"使用get()方法访问字典中某个键关联的值：{alien_0.get('color')}")

# 3) 访问字典中不存在的键
# print(alien_0['point'])
point_value = alien_0.get('point','No point value assigned.')
print(point_value)

# 使用get()方法与直接访问对比
# ----------------------------------------------------------------------------------
# 直接访问，键不存在必然报错，需要try 处理
try:
    score = alien_0['point']
    print(f"直接访问字典中不存在的键：{score}")
except KeyError as e:
    print(f"错误：键不存在{e}")

# 使用get()访问安全，不会出错
score_get = alien_0.get('point')
if  score_get is None:
    print(f"point键不存在")

# 链式操作
config ={
    'database':{
        'host':'localhost',
        'port':3306
    }
}
# 安全的链式访问
print(config.get('database',{}).get('port',3306))

# 更复杂的场景
max_connections = config.get('database',{}).get('pool',{}).get('max_connections',10)
print(max_connections)

# get()方法的应用实践
# 场景1：统计词频时，安全的增加计数
text = "apple banana apple orange banana apple li  lizhi"
words = text.split()
words_count = {}
for word in words:
    # words_count[word] += 1
    words_count[word] =words_count.get(word,0) + 1
print(f"计算词频：{words_count}")

# 场景2：配置文件读取
config ={
    'host':'localhost',
    'port':3306
}
# 安全读取配置项
# 使用默认值30s
timeout = config.get('timeout',30)
# 使用默认值False
debug = config.get('debug',False)
print(f"超时时间：{timeout}秒，调试时间：{debug},配置文件内容：{config}")

# 字典常用方法
# --------------------------------------------------------------------------------------------
# 1.检查键是否存在
graduate = {'name': '李四', 'age': 20, 'major': '计算机科学','graduate_year':'2025','degree':'Master'}
# True
print('name' in graduate)
# True
print('major' in graduate)
# False
print('score' in graduate)

# 方法2 ：使用keys()方法
print('name' in graduate.keys())

# 方法3：检查值是否存在
print('李四' in graduate.values())

# 方法4：检查键值对是否存在
print(('name','李四') in graduate.items())

#字典长度、字典复制
# ----------------------------------------------------------------------------------------
# 获取字典长度（键值对数量）
print(len(graduate))

# 浅拷贝字典
graduate_copy = graduate.copy()
print(f"浅拷贝字典后，查看拷贝字典的情况：{graduate_copy}")

# 深拷贝（需要拷贝模块）
import  copy
graduate_deepcopy = copy.deepcopy(graduate)
print(f"深拷贝字典后，查看拷贝后字典的情况：{graduate_deepcopy}")

# 字典视图对象
# -------------------------------------------------------------------------------------
# keys(), values(), items() 返回的是视图对象
# 视图主要特点：
# 动态性：当字典改变时，视图会自动更新。
# 可迭代：可以用于循环遍历。
# 支持成员测试：可以使用 in 运算符。
# 不支持索引：不能通过下标直接访问，但可以转换为列表。
graduate_keys_view = graduate.keys()
print(f"查看keys()方法返回的类型，{type(graduate_keys_view)}")
graduate_values_view = graduate.values()
print(f"查看values()方法返回的类型，{type(graduate_values_view)}")
graduate_items_view = graduate.items()
print(f"查看items()方法返回的类型，{type(graduate_items_view)}")
# 视图对象是动态变化的，会反映字典的变化
graduate['major'] = '通信工程'
print(f"查看视图对象的变化：{list(graduate_items_view)}")

# 嵌套字典操作
# -----------------------------------------------------------------------------------
# 定义嵌套字典
company ={
    'employee_1':{
        'name':'maying',
        'age':45,
        'department':'技术部',
        'skill':['python','java','c++'],
        'city':'北京'
    },
    'employee_2': {
        'name': 'zhongmin',
        'age': 55,
        'department': '项目部',
        'skill': ['sql', 'java', 'english'],
        'city': '上海'
    },
    'employee_3': {
        'name': 'jiehao',
        'age': 47,
        'department': '产品部',
        'skill': ['产品讲解', '表达', 'ppt'],
        'city': '上海'
    }
}

# 访问嵌套字典的值
# 方法1：get()
print(company.get('employee_1',{}).get('skill',0)[0])
# 方法2：
print(company['employee_1']['name'])
print(company['employee_1']['skill'][1])

# 修改嵌套的值
company['employee_1']['name'] ='Mayer'
company['employee_1']['skill'][1] = 'javaweb'
#遍历嵌套字典
for employee_id,employee_info in company.items():
    print(f"\n员工ID：{employee_id},员工信息类型:{type(employee_info)}")
    for okey,ovalue in employee_info.items():
        print(f"{okey}-----------------------{ovalue}")

# 使用get()方法安全访问嵌套字典
salary = company.get('employee_2',{}).get('salary',10000)
print(f"默认工资：{salary}")


# 字典推导式高级用法
# ----------------------------------------------------------------------
# 基本字典推导式
squares = {x:x**2 for x in  range(1,10)}
print(f"使用基本推导式：{squares}")
# 带条件的字典推导式
even_squares = {x:x**2 for x in range(1,10) if x % 2 == 0}
print(f"带条件的字典推导式：{even_squares}")
# 反转字典（键值互换）
reversed_graduate = {ovalue:okey for okey,ovalue in graduate.items()}
print(f"反转字典后：{reversed_graduate}")
# 合并两个列表为字典
list_1 =['name','age','city','country','major']
list_2 =['Mayer','30','上海','中国','通信工程']
ditionary_combine = {okey:ovalue for okey,ovalue in zip(list_1,list_2)}
print(f"列表合并后的字典为：{ditionary_combine}")

# 处理字符串，统计字符频率
text =" hello world i love you , you are the real world"
char_count = {char:text.count(char) for char in set(text) if char != ' '}
print(char_count)

# 字典经典方法总结
# -----------------------------------------------------------------------------------------------------------------------------------------
# 方法	                                              描述	                                                                       示例
# clear()	                                       移除所有元素	                                                                d.clear()
# copy()	                                     返回字典的浅拷贝	                                                                 d.copy()
# fromkeys(iterable[, value])	               从可迭代对象创建新字典	                                                       dict.fromkeys(['a','b'], 0)
# get(key[, default])	                          安全获取值	                                                              d.get('key', 'default')
# items()	                                    返回键值对视图	                                                               for k,v in d.items():
# keys()	                                       返回键视图	                                                                for k in d.keys():
# pop(key[, default])	                         移除并返回值	                                                                 value = d.pop('key')
# popitem()	                                 移除并返回最后插入的键值对	                                                         k,v = d.popitem()
# setdefault(key[, default])	              获取值，键不存在时设置默认值	                                                   d.setdefault('key', 0)
# update([other])	                         用另一个字典更新当前字典	                                                         d.update({'x': 1})
# values()	                                     返回值视图	                                                                 for v in d.values():


#
# -----------------------------------------------------------------------------------------------------------------------------------------

# counter()函数
# Counter 是 Python 标准库 collections 模块中的一个类，用于计数可哈希对象。它是一个字典的子类，其中元素存储为字典键，计数存储为字典值。
# ----------------------------------------------------------------------------------------------------------------

from collections import Counter

# # 创建空计数器
counter_1 = Counter()
print(f"创建空计算器：{counter_1}")

# 从序列创建计数器 Counter({'apple': 3, 'banana': 2, 'orange': 1})
counter_2 = Counter(['apple', 'banana', 'apple', 'orange', 'banana', 'apple'])
print(f"从序列创建空计数器：{counter_2}")
# 从字符串创建（统计字符出现次数）   Counter({'a': 5, 'b': 2, 'r': 2, 'c': 1, 'd': 1})
counter_3 = Counter("abracadabra")
print(f"从字符串创建（统计字符出现次数）{counter_3}")

# 从字典创建
counter_4 = Counter({'red': 4, 'blue': 2})
print(f"从字典创建：{counter_4}")

# 从关键字参数创建
counter_5 = Counter(cats = 4,dogs =8)
print(f"从关键字参数创建{counter_5}")
#------------------------------------------------------------------------------------
# 访问元素
my_counter = Counter(['a', 'b', 'c', 'a', 'b', 'a'])
# 获取计数
print(f"a计数：{my_counter['a']}\nb计数：{my_counter['b']}\nb计数：{my_counter['b']}\nc计数：{my_counter['c']}\nd计数：{my_counter['d']}")

# 获取所有元素
print(list(my_counter.elements()))

# 获取最常见的n个元素
print(f"获取最常见的的2个元素：{my_counter.most_common(2)}\n全部元素按频率排序：{my_counter.most_common()}")

# 获取键和值
print(f"获取键：{my_counter.keys()}\n获取值：{my_counter.values()}")
# ----------------------------------------------------------------------
# 更新计数器                  Counter({'a': 1, 'b': 1, 'c': 1, 'd': 1, 'e': 1, 'f': 1, 'g': 1, 'h': 1})
my_counter_2 =c = Counter(['a', 'b', 'c','d','e','f','g','h'])
print(f"{my_counter_2}")
#  增加计数                   增加计数：Counter({'a': 2, 'b': 2, 'd': 2, 'e': 2, 'c': 1, 'f': 1, 'g': 1, 'h': 1})
my_counter_2.update(['a','b','d','e'])
print(f"增加计数：{my_counter_2}")
# 增加计数（字典）              Counter({'e': 102, 'h': 51, 'a': 12, 'b': 2, 'd': 2, 'c': 1, 'f': 1, 'g': 1})
my_counter_2.update({'a':10,'e':100,'h':50})
print(f"增加计数字典形式：{my_counter_2}")

# 从另一个Counter更新          Counter({'e': 102, 'h': 51, 'a': 17, 'b': 4, 'd': 3, 'c': 2, 'r': 2, 'f': 1, 'g': 1})
c2 = Counter('abracadabra')
my_counter_2.update(c2)
print(f"从另一个Counter更新:{my_counter_2}")
# ----------------------------------------------------------------------
# update()方法
# update() 是 Python 字典（dict）的一个内置方法，用于将一个字典的键值对更新到另一个字典中
# ----------------------------------------------------------------------
dict1 = {'a':1,'b':2}
dict2 ={'b':3,'c':4}
dict1.update(dict2)
print(f"更新后的字典：{dict1}")

# ---------------------------------------------------------------------

def example_function(**kwargs):

    # 步骤1：创建默认值字典
    defaults ={
        'name':'Mayer',
        'age':0,
        'city':'北京',
        'country':'中国',
        'sex':'male',
        'active':True
    }

    print(f"更新前的defaults:{defaults}")
    print(f"传入的kwargs:{kwargs}")
    # 步骤2：使用update()合并字典
    defaults.update(kwargs)
    print(f"更新后的defaults:{defaults}")
    return defaults

# 测试
result = example_function(name ="张三",age = 35,city = '上海',sex = 'femal',job ="工程师")
print(f"最终结果：{result}")

# --------------------------------------------------------------------------------
# 应用场景：配置管理系统
# --------------------------------------------------------------------------------
class ConfigurationManager:
    """配置管理器"""
    def __init__(self,**kwargs):
        # 默认配置
        self.defaults={
            'debug':False,
            'log_level':'INFO',
            'max_connections':10,
            'timeout':30,
            'database':{
                'host':'localhost',
                'port':5432
            }
        }
        # 应用用户提供的配置
        self.apply_configuration(**kwargs)

    def apply_configuration(self,**kwargs):
        """应用配置更新"""
        print(f"应用配置更新：{kwargs}")
        # 简单更新（浅合并）
        self.defaults.update(kwargs)
        # 处理嵌套字典的特殊情况
        for key,value in kwargs.items():
            if isinstance(value,dict) and isinstance(self.defaults.get(key),dict):
                # 深度合并嵌套字典
                self.defaults[key].update(value)

    def get_config(self,key = None):
        """获取配置"""
        if key:
            return self.defaults.get(key)
        return self.defaults.copy()

# 使用示例
config_manager = ConfigurationManager(
    debug = True,
    timeout = 60,
    database = {'host':'192.168.1.100','pool_size':20}
)
print("最终配置：")
print(config_manager.get_config())

# -------------------------------------------------------------------
# 一次性深度合并所有配置
# -------------------------------------------------------------------
def apply_configuration_correct_v3(self,**kwargs):
    print(f"\n传入的kwargs:{kwargs}")
    print(f"更新前的defaults:{self.defaults}")
    # 使用递归函数深度合并
    self.defaults = self.deep_merge(self.defaults,kwargs)
    print(f"\n最终结果：{self.defaults}")

def deep_merge(self,dict1,dict2):
    """深度合并两个字典，返回新字典"""

    for key,value in dict2.items():
        if key in dict1 and  isinstance(dict1[key],dict) and isinstance(value,dict):
            # 递归
            self.deep_merge(result[key],value)
        else:
            # 非字典值或新键，直接赋值
            dict1[key] = value
    return dict1
# ---------------------------------------------------------------------
# 示例1：
class ConfigurationManager:
    def __init__(self,**kwargs):
        # 默认配置
        self.defaults ={
            'database':{
                'host':'localhost',
                'port':5432,
                'credentials':{
                    'username':'admin',
                    'password':'secret'
                }
            },
            'server':{
                'port':8080
            },
            'debug':False,
            'log_level':'INFO'
        }

        # 应用用户提供的配置
        self.apply_configuration(**kwargs)

    def my_deep_merge(self,dict1,dict2):
        """深度合并两个字典，返回新字典"""
        # 此方法是错误的，因为每次执行一次调用都用重新拷贝一个字典，这个字典随着迭代的深入，是变化的，最终返回的仅是最后一次拷贝的字典的返回至
        # result1 = dict1.copy()

        for key,value in dict2.items():
            if key in dict1 and isinstance(dict1[key],dict) and isinstance(value,dict):
                self.my_deep_merge(dict1[key],value)
            else:
                dict1[key] = value
        return dict1


    def apply_configuration(self,**kwargs):
        """应用配置更新"""
        print('-'*50)
        print(f"更新前的配置：{self.defaults}")
        print(f"传入的更新：{kwargs}")

        self.defaults = self.my_deep_merge(self.defaults,kwargs)

        print(f"更新后的配置：{self.defaults}")
        print('-'*50)

print("测试1：部分更新嵌套字典")
config1 = ConfigurationManager(
    # 理解位置参数与关键字参数的区别，特别是传参的时候
    database = {
        'host':'192.168.1.100',
        'credentials':{'password':'new_password'}

    }
)

print(f"测试2:添加新配置")
config2 = ConfigurationManager(
    debug = True,
    new_setting = '新配置',
    database ={'max_connections':20}
)

print(f"测试3：多层嵌套更新")
config3 = ConfigurationManager(
    database = {
        'host':'10.0.0.1',
        'credentials':{
            'username':'superuser',
            'timeout':30,
            'ssl':{'enabled':True,'rate_limit':1000}
        }
     },
    server ={
        'port':8090,
        'security':{'firewall':True,'rate_limit':1000}
    }
)

# ------------------------------------------------------------------
# 使用字典解包
# ------------------------------------------------------------------

def using_dict_unpacking():

    defaults ={'a':1,'b':2}
    overrides ={'b':3,'c':4}
    # 方法1：使用update()
    result1 = defaults.copy()
    result1.update(overrides)
    print('-'*30)
    print(f"update()方法：{result1}")

    # 方法2：使用字典解包
    result2 = {**defaults,**overrides}
    print('-' * 30)
    print(f"使用字典解包：{result2}")
    # 方法3：使用多字典解包
    extra = {'d':5}
    result3 = {**defaults,**overrides,**extra}
    print('-' * 30)
    print(f"使用多字典解包：{result3}")

using_dict_unpacking()

# -----------------------------------------------------------
# 链式更新
# ----------------------------------------------------------
def chain_updates_example():
    # 基础默认值
    config = {
        'app_name':'Myapp',
        'version':'1.0.0',
        'environment':'development'
    }
    # 环境特定的默认值
    env_defaults ={
        'development':{
            'debug':True,
            'log_level':'DEBUG',
            'api_url':'http://localhost:8000'
        },
        'production':{
            'debug':False,
            'log_level':'WARNING',
            'api_url':'https://api.example.com'
        }
    }

    user_config = {
        'log_level':'INFO',
        'max_workers':4
    }

    cli_args = {
        'debug':False,
        'api_url':'http://127.0.0.1:8090'
    }
    print('-'*30)
    print("更新前：",config)
    # 1. 应用环境默认值
    env = config['environment']
    config.update(env_defaults.get(env,{}))
    print(f"应用环境'{env}',默认值后：",config)
    # 2. 应用用户配置
    config.update(user_config)
    print('-' * 30)
    print("应用用户配置后：",config)

    # 3. 应用命令行参数（最高优先级）
    config.update(cli_args)
    print("应用命令行参数后：",config)

    return config


chain_updates_example()

# -----------------------------------------------------------------------
# 示例2：API请求参数处理
import requests
from typing import Dict,Any

def make_api_request(url:str,**kwargs) ->Dict[str,Any]:
    """
    发送 API 请求
    Args:
        url: 请求的 URL
        **kwargs: 请求参数，可以覆盖默认值
    """

    defaults = {
        'method':'GET',
        'timeout':30,
        'headers':{
            'User_Agent':'MyApp/1.0',
            'Content-Type':'application/json'
        },
        'params':{},
        'json':None
    }
    # 用用户参数更新默认值
    defaults.update(kwargs)

    print('-' * 50)
    print(f"请求URL：{url}")
    print(f"最终请求参数：{defaults}")

    # 在实际应用中，这里会调用request.request()
    # response = requests.request(url,**defaults)
    # return  response.json()

request_config = make_api_request(
    'https://api.example.com/users',
    method ='POST',
    headers = {'Authorization':'Bearer token123'},
    json = {'name':'张三','email':'zhangsan@example.com'},
    timeout = 30
)

# ----------------------------------------------------------------------

























# ----------------------------------------------------------------------
# 算数计算
my_counter_3 = Counter(a = 3 ,b = 11,c = 9,f = 5 )
my_counter_4 = Counter(a = 13 ,b = 11,c = 13,f = 15 )

# 加法            Counter({'b': 22, 'c': 22, 'f': 20, 'a': 16})
print(f"加法：{my_counter_3+my_counter_4}")

# 减法（只保留正数）    Counter({'a': 10, 'f': 10, 'c': 4})
print(f"减法：{my_counter_4 - my_counter_3}")

# 交集（取最小值）    Counter({'b': 11, 'c': 9, 'f': 5, 'a': 3})
print(f"交集：{my_counter_3 & my_counter_4}")

#  并集（取最大值）   Counter({'f': 15, 'a': 13, 'c': 13, 'b': 11})
print(f"并集：{my_counter_3  | my_counter_4}")

# ----------------------------------------------------------------------
# 应用场景1：统计单词频率
text = "apple banana apple orange banana apple mango"
words = text.split()
word_count = Counter(words)
print(f"统计词频：{word_count}")

# 找出最常见的词
"""
word_counts 是一个 Counter 对象。
most_common(n) 是 Counter 的一个方法，返回一个列表，列表中包含前 n 个最常见的元素及其计数的元组，按频率从高到低排序。
most_common(1) 返回一个包含一个元组的列表，这个元组是出现次数最多的那个元素及其计数，形式为 (元素, 计数)。
然后通过 [0] 从这个列表中取出第一个（也是唯一一个）元组。
最后将这个元组赋值给变量 most_common_word。
所以，most_common_word 将是一个元组，包含两个元素：第一个是出现最多的单词，第二个是该单词出现的次数。
如果你只想要单词本身，可以这样写：
word = word_counts.most_common(1)[0][0]
或者，如果你只想要次数：
count = word_counts.most_common(1)[0][1]

"""
most_common_word = word_count.most_common(1)[0]
# 等价于以下：
# most_common_word = word_count.most_common(2)
# first_mosst_common_word = most_common_word[0]
print(f"最常出现单词{most_common_word[0]},出现次数：{most_common_word[1]}")

# ----------------------------------------------------------------------------
# 应用场景2：统计投票结果
# ----------------------------------------------------------------------------
votes = ['Alice', 'Bob', 'Alice', 'Charlie', 'Bob', 'Alice', 'Alice']

vote_counts = Counter(votes)
print("投票结果:")
for candidate, count in vote_counts.most_common():
    print(f"  {candidate}: {count} 票")

# 找出胜者
winner = vote_counts.most_common(1)[0]
print(f"\n胜者: {winner[0]}, 得票: {winner[1]}")






















































































