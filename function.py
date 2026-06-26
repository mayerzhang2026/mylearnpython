

# 函数是第一类对象
# 在Python中，函数是第一类对象，这意味着：
# 1. 可以赋值给变量
# 2. 可以作为参数传递
# 3. 可以作为返回值
# 4. 可以存储在数据结构中

# 函数（）与  函数区别
# 	              wrapper   	                  wrapper()
# 含义	       函数对象本身	                    调用函数并返回结果
# 类型	         函数对象	                      函数返回值（可能是任何类型）
# 使用场景	   作为参数传递、赋值给变量	        执行函数体中的代码
# ----------------------------------------------
# 类方法与实例方法
# ----------------------------------------------
"""
cls 和 self 的区别
self：在实例方法中，表示类的实例（对象），是实例方法的第一个参数。
cls：在类方法中，表示类本身，是类方法的第一个参数。

"""
from warnings import deprecated

import requests


class MyClass:
    def instance_method(self):
        print(f"实例方法被调用，self代表实例：{self}")

    @classmethod
    def class_method(cls):
        print(f"类方法被调用，cls代表类：{cls}")
# 直接通过类调用类方法
MyClass.class_method()
# 类实例化后，通过实例调用实例方法
my_class = MyClass()
# TypeError: MyClass.instance_method() missing 1 required positional argument: 'self'
# MyClass.instance_method()
my_class.instance_method()
# ------------------------------------------------------------------------------------------
# 类方法使用装饰器 @classmethod 定义，第一个参数是 cls，代表当前类
class  Person:
    # count = 0 相同
    count:int = 0
    def __init__(self,name):
        self.name = name
        # 区分Person.count 与 self.count 的区别
        Person.count+=1
    @classmethod
    def get_count(cls):
        # 通过cls访问类变量
        return cls.count

print(f"通过类访问类方法：{Person.get_count()}")
# 实例化
person_1 = Person("Mayerzhang")
# 通过实例访问类方法
print(f"通过实例访问类方法：{person_1.get_count()}")

#------------------------------------------------------------------------------
# 使用cls创建实例
"""
类方法中的cls是第一个参数，它代表调用该方法的类。例如，如果Person类调用from_birth_year，那么cls就是Person。
如果有一个子类Student(Person)，并且通过Student.from_birth_year调用，那么cls就是Student.

类方法中的局部变量（如current_year和jisuan_age）在方法执行完毕后就会销毁，它们只是用于临时计算。
类方法的用途：通常用于创建类的实例，但可能通过不同的方式（比如这里通过出生年份计算年龄）或者操作类属性。
在这个例子中，我们通过cls(name, age)来创建实例。这相当于调用Person(name, age)，但是因为我们用的是cls，所以如果这个类方法被子类继承，子类调用这个类方法时，创建的会是子类的实例。
类方法不能访问实例属性（因为类方法没有self参数，不能访问实例），但是可以访问类属性（通过cls)
"""

# ---------------------------------------------------------------------------
class Person:
    count = 0
    def __init__(self):
        self.__class__.count += 1  # 修改类属性

print(f"注意类属性、实例属性的区别：{Person.count}")
p1 = Person()
print(f"注意类属性、实例属性的区别：{Person.count}")
p2 = Person()
print(f"注意类属性、实例属性的区别：{Person.count}")  # 2
print(p1.count)  # 2 (访问到类属性)
# -----------------------------------------------------------------------
class Person:
    count = 0  # 类属性

    def __init__(self):
        # self.ccount =self.count + 1
        # 等价于
        self.count += 1  # 创建实例属性，遮盖类属性

p1 = Person()
p2 = Person()
print(Person.count)  # 0 (类属性未改变)
print(p1.count)  # 1 (实例属性)
print(p2.count)  # 1 (另一个实例属性)

# --------------------------------------------------------------------------
# 继承情况下:类属性、实例属性的区别
class Person3:
    # Person类的计数器
    count : int = 0
    def __init__(self):
        Person3.count += 1

class Student(Person3):
    # Student类也有自己的计数器
    count : int = 0
    def __init__(self):
        # 调用父类的__init__，这会增加Person.count
        super().__init__()

print(f"创建2个Person 实例如下：\n")
person_3 = Person3()
print(f"实例属性，person_3: {person_3.count}")
person_4 = Person3()
print(f"类属性，Person3: {Person3.count}")
print(f"类属性，Student: {Student.count}")
print(f"实例属性，person_3: {person_3.count}")
print(f"实例属性，person_4: {person_4.count}")

print("\n创建2个Student实例:")
s1 = Student()
s2 = Student()
print(f"类属性，Person3:{Person3.count}")      # 4 (增加了2个)
print(f"类属性,Student: {Student.count}")    # 0 (没有改变)
print(f"实例属性，Person3:{person_3.count}")     # 4
print(f"实例属性,Student: {person_4.count}")    # 4
print(f"实例属性，s1:{s1.count}")
print(f"实例属性,s2: {s2.count}")
#-----------------------------------------------------------
# 类方法中的一个常见用途是作为工厂方法，创建类的实例。
class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    @classmethod
    def from_birth_year(cls,name,birthyear):
        # 这是一个局部变量，只在方法执行期间存在
        current_year = 2025
        # 同样也是局部变量
        jisuan_age = current_year - birthyear
        return cls(name,jisuan_age)
person_5 = Person.from_birth_year("Mayer",1990)
print(f"实例person_5的姓名：{person_5.name},其年龄为：{person_5.age}")
# ------------------------------------------------------------
## cls 的多态性
# 在继承中，类方法中的 cls 会自动指向子类，这样工厂方法就可以创建子类的实例。

class Animal:
    count :int = 0
    attr:str ="父类的类属性"
    def __init__(self,name,age):
        self.pname = name
        self.page = age

    @classmethod
    def create(cls,cname,cage):
        return cls(cname,cage)

class Dog(Animal):
    pass

animal = Animal.create("JieHao",5)
print(f"animal:{animal.pname},年龄：{animal.page}")
dog = Dog.create("JieHao2",6)
print(f"Dog:姓名：{dog.pname},年龄：{dog.page},{dog.count},{dog.attr}")
# ----------------------------------------------------------------
# cls 和 __class__
# 在实例方法中，可以通过 self.__class__ 获取到类，类似于类方法中的 cls

class MyClass:
    def instance_method(self):
        print(f"实例方法中，self.__class__是：{self.__class__}")

    @classmethod
    def class_method(cls):
        print(f"类方法中，cls是：{cls}")
obj = MyClass()
# 实例方法中，self.__class__是：<class '__main__.MyClass'>
obj.instance_method()
# 类方法中，cls是：<class '__main__.MyClass'>
MyClass.class_method()

# 使用 cls 实现单例模式
class Singleton:
    _instance = None

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            """类属性可以存储任何类型的值，包括类的实例对象"""
            cls._instance = cls()
        return cls._instance
sgle_1 = Singleton.get_instance()
sgle_2 = Singleton.get_instance()
print(f"是否为同一个实例{sgle_1 is  sgle_2 }")
# ---------------------------------------------------------
"""
cls 是类方法的第一个参数，代表类本身。通过 cls，我们可以在类方法中访问类变量，创建新的实例（包括在子类中正确创建子类实例），以及实现与类相关的其他操作。
类方法的一个关键优势是在继承中，cls 会指向当前类（可能是子类），从而支持多态。
"""
class MyClass:
    @classmethod
    def class_method(cls):  # cls 指代 MyClass
        print(f"我是类方法，cls是：{cls}")
        return cls  # 返回类本身

class Person:
    def __init__(self,name):
        self.name = name
    #     实例方法
    def instance_method(self):
        print(f"实例方法：我叫{self.name}")

    @classmethod
    def class_method(cls):
        print(f"类方法：我是类{cls.__name__}")

    @staticmethod
    def static_method():
        print(f"静态方法：不需要self 或 cls")

p = Person('JieHaoLI')
# 实例方法：我叫JieHaoLI
p.instance_method()
# 类方法：我是类Person
Person.class_method()
# 静态方法：不需要self 或 cls
Person.static_method()
# ---------------------------------------------------
# 访问和修改类属性
class Product:
    tax_rate : int = 0.1
    def __init__(self,name,price):
        self.pname = name
        self.pprice = price

    @classmethod
    def set_tax_rate(cls,new_rate):
        """修改类的税率"""
        cls.tax_rate = new_rate
        print(f"税率已修改为：{new_rate}")

    @classmethod
    def get_tax_rate(cls):
        """获取类的税率"""
        return cls.tax_rate

    def get_price_with_tax(self):
        """实例方法中也可以访问类属性"""
        return self.pprice * (1 + Product.tax_rate)
# 修改类属性
Product.set_tax_rate(0.15)
print(Product.get_tax_rate())

product_1 = Product("Book",100)
print(product_1.get_price_with_tax())

# -----------------------------------------------------------------------
# 继承中的多态
class Animal:

    @classmethod
    def create(cls):
        """工厂方法，根据cls创建相应类型的实例"""
        print(f"创建{cls.__name__}实例")
        return cls()
class Dog(Animal):
    def speak(self):
        return "汪汪叫"

class Cat(Animal):
    def speak(self):
        return "喵喵叫"
dog = Dog.create() # cls 是 Dog，创建 Dog 实例
cat = Cat.create()# cls 是 Cat，创建 Cat 实例
# --------------------------------------------------
# cls 的工作原理

class MyClass:
    @classmethod
    def my_classmethod(cls):
        return cls

# cls 实际上就是类本身
print(MyClass.my_classmethod() is MyClass)  # True

# 可以通过类或实例调用
obj = MyClass()
print(obj.my_classmethod() is MyClass)  # True
# ---------------------------------------------
class Base:
    @classmethod
    def get_class(cls):
        return cls

class Derived(Base):
    pass

# 在继承中，cls指向实际的类
b = Base()
d = Derived()
# <class '__main__.Base'>
print(b.get_class())
# <class '__main__.Derived'>
print(d.get_class())
# True
print(type(d) is d.get_class())

# ------------------------------------------------
# 应用场景1：数据库应用场景；

class User:
    def __init__(self,id,name,age,email):
        self.id = id
        self.name = name
        self.age = age
        self.email = email

    @classmethod
    def get_by_id(cls,user_id):
        """从数据库获取用户（模拟）"""
        # 这里应该查询数据库
        # 但为了演示，我们模拟返回一个实例
        return cls(user_id,"xxxxx",36,f"{user_id}@example.com")

    @classmethod
    def get_all(cls):
        """获取所有用户"""
        users_data =[
            (1,"Alice",20,"alice@example.com"),
            (2,"Bob",30,"bob@example.com")
        ]
        """
        cls(*data)     # 等价于：cls(data[0], data[1], data[2], ...)
        cls：代表类本身
        *data：解包操作符，将可迭代对象 data 解包为多个参数
        *data 中的 * 是解包运算符，它将元组 data 解包成两个独立的位置参数，传递给 cls 的构造函数。所以 cls(*data) 等价于 cls(data[0], data[1])，前提是 data 有两个元素
        """
        return [cls(*data) for data in users_data]

user_1 = User.get_by_id(1)
print(user_1.name)

user_all = User.get_all()
for user_bianli in user_all:
    print(f"id:{user_bianli.id},姓名：{user_bianli.name},年龄：{user_bianli.age},邮箱：{user_bianli.email}")
# -------------------------------------------------------------------------------------------------
# 应用场景2：数据分析和处理

class Product:
    def __init__(self,id,name,price,category):
        self.id = id
        self.name = name
        self.price = float(price)
        self.category = category

    @classmethod
    def get_all(cls):

        """获取所有产品"""
        products_data = [
            (101, "笔记本电脑", 5999.99, "电子产品"),
            (102, "手机", 2999.99, "电子产品"),
            (103, "办公椅", 899.99, "家具"),
            (104, "咖啡机", 1499.99, "家电"),
            (105, "书籍", 59.99, "图书")
        ]
        return [cls(* data) for data in products_data]

    @classmethod
    def get_by_category(cls,category):
        """按类别筛选产品"""
        products = cls.get_all()
        return [ p for p in products if p.category == category]

    @classmethod
    def get_expensive_products(cls,min_price = 1000):
        """获取高价产品"""
        products = cls.get_all()
        return [p for p in products if p.price >= min_price]

# 使用
print(f"所有产品:\n")
for product in  Product.get_all():
    print(f"  {product.id}----{product.name}---------{product.price}--------{product.category}")
print(f"\n所有电子产品：")
for product in Product.get_by_category('电子产品'):
    print(f"  {product.id}----{product.name}---------{product.price}--------{product.category}")
print(f"\n 高价产品($1000)以上")
for product in Product.get_expensive_products():
    print(f"  {product.id}----{product.name}---------{product.price}--------{product.category}")
# 统计
total_value = sum(p.price for p in Product.get_all())
print(f"\n所有产品总价值：{total_value}")

# ---------------------------------------------------------------------------------------------
# 应用场景3：配置管理
class ServerConfig:
    def __init__(self,name,host,port,status):
        self.name = name
        self.host = host
        self.port = int(port)
        self.status = status

    @classmethod
    def get_all(cls):
        """获取所有服务器配置"""
        configs_data = [
            ("web_server", "192.168.1.100", "80", "active"),
            ("db_server", "192.168.1.101", "3306", "active"),
            ("backup_server", "192.168.1.102", "22", "inactive"),
            ("test_server", "192.168.1.103", "8080", "active")
        ]
        return [cls(* cd) for cd in configs_data]

    @classmethod
    def get_active_servers(cls):
        """获取活动服务器"""
        return [myserver for myserver in ServerConfig.get_all() if myserver.status =='active']

    def get_connection_string(self):
        return f"{self.host}:{self.port}"

print("所有服务器配置：")
for server in ServerConfig.get_all():
    if server.status =='active':
        status_icon = "🟢"
    else:
        status_icon = "🔴"
    print(f"{status_icon}{server.name}:{server.get_connection_string()}")
print("\n活动服务器：")
servers_active = ServerConfig.get_active_servers()
for server_active in servers_active:
    print(f"{server_active.name} {server_active.get_connection_string()}")

# ----------------------------------------------
# API数据处理


class Post:
    def __init__(self,id,title,body,user_id):
        self.id = id
        self.title = title
        self.body = body
        self.user_id = user_id

    @classmethod
    def get_all(cls,api_url="https://jsonplaceholder.typicode.com/posts"):
        r = requests.get(api_url)
        if r.status_code == 200:

            data_json = r.json()
            data_json_formatted = [(dj['id'],dj['title'],dj['body'],dj['userId'])for dj in data_json]
            return [ cls(* djf ) for djf in data_json_formatted]
        else:
            print(f"API请求失败：{r.status_code}")
            return []
    def summary(self,max_length = 50):
        """生成摘要"""
        if  len(self.body) <= max_length:
            return self.body
        else:
            return self.body[:max_length]+"..."
# 使用
print("从API获取帖子....")
p = Post.get_all()

# 只显示前5个帖子
for p_5 in p[:5]:
    print(f"\n摘要：{p_5.summary(100)}")
    print(f"\n标题：{p_5.title}")
    print(f"\n用户Id:{p_5.user_id}")
    print(f"\nId:{p_5.id}")
    print("-" * 50)

# lizi
response = requests.get("https://jsonplaceholder.typicode.com/posts")
print(response.text)
print(response.encoding)
print(response.url)
print(response.json())
print(response.status_code)

# --------------------------------------------------------------------------
# 结合缓存机制
import time

class Employee:
    _cache = None
    _cache_time = None
    CACHE_DURATION = 300

    def __init__(self,id,name,department,salary):
        self.id = id
        self.name = name
        self.department = department
        self.salary = salary

    @classmethod
    def get_all(cls,force_refresh = False):
        """获取所有员工，且不强制刷新，则使用缓存"""
        current_time = time.time()
        if (cls._cache is not None and cls._cache_time is not None and current_time -cls._cache_time < cls.CACHE_DURATION and not force_refresh ):
            print(f"使用缓存数据")
            return cls._cache
        print(f"从数据源读取数据.....")

        employees = [
            (1, "张三", "技术部", 15000),
            (2, "李四", "市场部", 12000),
            (3, "王五", "财务部", 13000),
            (4, "赵六", "技术部", 16000)

        ]

        cls._cache = [ cls(* myemployee) for myemployee in employees]
        cls._cache_time = time.time()
        return cls._cache

    @classmethod
    def get_by_department(cls,department):
        """按部门筛选员工"""
        employees = cls.get_all()
        return [ employee for  employee in employees if employee.department == department ]
print(f"第一次调用（会获取数据）：")
employees1 = Employee.get_all()
for emp in employees1:
    print(f" {emp.id}{'-'*5} {emp.name}{'-'*5}{emp.department}{'-'*5}{emp.salary}")

print("\n第二次调用（使用缓存）:")
employees2 = Employee.get_all()
print(f"员工数量: {len(employees2)}\n")
for emp2 in employees2:
    print(f" {emp2.id}{'-'*5} {emp2.name}{'-'*5}{emp2.department}{'-'*5}{emp2.salary}")

print("\n 按部门筛选")
tech_employees =Employee.get_by_department('技术部')
for emp3 in tech_employees:
    print(f" {emp3.id}{'-' * 5} {emp3.name}{'-' * 5}{emp3.department}{'-' * 5}{emp3.salary}")

print("\n强制刷新:")
employees4 = Employee.get_all(force_refresh=True)
for emp4 in employees4:
    print(f" {emp4.id}{'-' * 5} {emp4.name}{'-' * 5}{emp4.department}{'-' * 5}{emp4.salary}")

# ---------------------------------------------------------------------------------
# 分页功能
class Product:
    def __init__(self,id,name,price):
        self.id = id
        self.name = name
        self.price = price

    @classmethod
    def get_all(cls):
        """模拟获取所有产品"""
        products_data = [
            (i,f"产品{i}",i * 100) for i in range(1,101)
        ]
        return [ cls(* data ) for data in products_data]

    @classmethod
    def get_page(cls,page =1 ,page_size = 20):
        """分页获取产品"""
        all_products = cls.get_all()
        # 计算分页
        total = len(all_products)
        total_pages = (total+page_size-1)//page_size
        # 确保页码有效
        if page < 1:
            page = 1
        if page > total_pages:
            page = total_pages
        # 计算起始和结束索引
        start_idx = (page -1) * page_size
        end_idx = min(start_idx + page_size,total)
        # 获取当前页的数据
        page_data = all_products[start_idx:end_idx]

        return {
            'page':page,
            'page_size':page_size,
            'total':total,
            'total_pages':total_pages,
            'products':page_data,
            'has_prev':page > 1,
            'has_next':page < total_pages
        }
print(f"分页获取产品:\n")
result = Product.get_page(page =1 ,page_size= 30)

print(f"第{result['page']}页/共{result['total_pages']}页")
print(f"显示{len(result['products'])}个产品(共{result['total']})个")

for product in result['products']:
    print(f" {product.id}{'-' * 5}{product.name}{'-' * 5}{product.price}")
print(f"\n上一页：{'有' if result['has_prev'] else '无'} ")
print(f"下一页：{'有' if result['has_next'] else '无'}")


# ----------------------------------------------
# 内置装饰器：@staticmethod
"""
@staticmethod 是 Python 中的一个装饰器，用于定义静态方法。静态方法：
属于类，但不访问实例或类本身
不需要 self 或 cls 参数
类似于普通函数，但逻辑上组织在类中
"""
# 基本使用
class Calculator:
    @staticmethod
    def add(x,y):
        return x +y

    @staticmethod
    def multiply(x,y):
        return x * y

# 调用方式：可以通过类直接调用，也可以通过实例调用
print(f"通过类直接调用：{Calculator.add(5,3)}")

# 通过实例调用
calc = Calculator()
print(f"通过实例调用：{calc.multiply(4,6)}")

# ----------------------------------------------
# 注意事项
class BadExample:
    name:str = "Mayer"
    age:int
    # 错误的用法：静态方法中尝试访问实例属性
    @staticmethod
    def bad_method():
        # 这里不能使用 self
        # print(self.name)  # 错误！
        pass
        # 正确的做法：如果需要访问实例属性，不要用静态方法
    def good_method(self):
        print(self.name)
be = BadExample()
be.good_method()
print(be.name)
# --------------------------------------------------------------------------------------
"""
类就像是一个工厂，实例就是工厂生产的产品。实例方法是产品能执行的功能（可能需要用到产品自身的属性），类方法是工厂本身能执行的功能（可能需要用到工厂的属性，比如工厂的规模、地址等），
而静态方法就像是工厂里的一个工具箱，它放在工厂里，但不依赖于工厂也不依赖于产品，只是一个工具，谁都可以用，放在工厂里只是为了组织和管理方便。

静态方法的理解：

静态方法不需要访问实例属性（self）也不访问类属性（cls）。
它只是一个普通的函数，只是被放在类里面，目的是为了和类有逻辑上的关联。
调用静态方法时，不需要创建类的实例，可以直接通过类名调用。

注意：静态方法不能访问实例属性（因为没self）也不能访问类属性（因为没cls），它只能访问自己的参数

"""
class Toolbox:
    tools = ["锤子", "螺丝刀"]
    """工具箱类比"""
    def __init__(self,owner):
        self.owner = owner

    # 实例方法：操作具体工具箱（需要self)
    def add_tool(self,tool):
        print(f"给{self.owner} 的工具添加{tool}")
    # 类方法：操作工具箱这个类别（需要cls）
    @classmethod
    def show_all_tools(cls):
        """
        cls 和 self 的区别
        self：在实例方法中，表示类的实例（对象），是实例方法的第一个参数。
        cls：在类方法中，表示类本身，是类方法的第一个参数。
        """
        print(f"所有工具箱都有：{cls.tools}")

    @staticmethod
    def convert_units(cm):
        """单位转换 - 不依赖工具箱也不依赖具体工具"""
        return cm * 0.3937

toobox = Toolbox("Mayer")

toobox.add_tool("电锯")
toobox.show_all_tools()
toobox.convert_units(10)

# -------------------------------------------------------------------
# 特性	    实例方法	   类方法	                       静态方法
# 参数	    self	     cls	                         无
# 访问实例	可以	        不可以	                       不可以
# 访问类属性	可以	         可以	                       不可以
# 调用方式	对象.方法()	类.方法() 或 对象.方法()	类.方法() 或 对象.方法()
# 目的	操作实例数据	 操作类数据/工厂方法	              工具函数
#
# -------------------------------------------------------------------
# 为什么静态方法不能访问类属性？
class Example:
    class_variable = "类变量"

    @staticmethod
    def static_method():
        # 这些都会报错！
        # print(self.class_variable)  # ❌ 没有self
        # print(cls.class_variable)   # ❌ 没有cls
        # print(class_variable)       # ❌ 找不到这个变量
        print("我是静态方法")

    @staticmethod
    def bad_example():
        """错误的用法示范"""
        # 尝试访问类属性（会失败）
        # print(Example.class_variable)  # ❌ 虽然语法正确，但逻辑错误

        # 原因：静态方法不应依赖类状态
        # 如果硬要访问，说明应该用类方法
# --------------------------------------------------------
class MathOperations:
    """数学操作类 - 演示三种方法的区别"""

    PI = 3.14159  # 类属性

    def __init__(self, value):
        self.value = value  # 实例属性

    # 实例方法：操作具体数据
    def double(self):
        """翻倍当前实例的值"""
        return self.value * 2  # ✅ 访问实例属性

    # 类方法：操作类本身
    @classmethod
    def get_pi(cls):
        """获取圆周率"""
        return cls.PI  # ✅ 访问类属性

    @classmethod
    def create_from_string(cls, string_value):
        """从字符串创建实例 - 工厂方法"""
        return cls(float(string_value))

    # 静态方法：独立工具
    @staticmethod
    def add_numbers(a, b):
        """加法操作"""
        # ❌ 不能访问 self.value
        # ❌ 不能访问 cls.PI
        return a + b  # ✅ 只操作参数

    @staticmethod
    def celsius_to_fahrenheit(celsius):
        """温度转换"""
        return (celsius * 9 / 5) + 32
# -----------------------------------------------------------
class Student:
    school_name = "清华大学"  # 类属性

    def __init__(self, name):
        self.name = name  # 实例属性

    # 实例方法：自动传入 self
    def say_hello(self):
        print(f"你好，我是{self.name}")  # ✅ 可以访问实例属性

    # 类方法：自动传入 cls
    @classmethod
    def get_school(cls):
        print(f"学校是{cls.school_name}")  # ✅ 可以访问类属性

    # 静态方法：什么都不自动传入
    @staticmethod
    def calculate_average(scores):
        # ❌ 这里没有 self，所以不能访问 self.name
        # ❌ 这里没有 cls，所以不能访问 cls.school_name
        print(f"平均分是{sum(scores) / len(scores)}")  # ✅ 只能访问传入的参数
# ---------------------------------------------------------------------------

class BankAccount:
    bank_name = "中国银行"  # 类信息
    interest_rate = 0.03  # 类信息

    def __init__(self, owner, balance):
        self.owner = owner  # 实例信息
        self.balance = balance  # 实例信息
        self.account_id = 1001  # 实例信息

    def show_info(self):
        # 这个方法能看到所有信息：
        print(f"所有者: {self.owner}")  # 能看到实例信息
        print(f"银行: {self.bank_name}")  # 能看到类信息（通过self）
        print(f"利率: {self.interest_rate}")  # 能看到类信息

    @classmethod
    def update_interest(cls, new_rate):
        # 这个方法只能看到类信息：
        cls.interest_rate = new_rate  # 能看到类信息
        # print(self.owner)                   # ❌ 看不到实例信息

    @staticmethod
    def calculate_interest(principal, rate, years):
        # 这个方法什么都看不到，只能看到传入的参数：
        return principal * (1 + rate) ** years
        # ❌ 看不到 self.owner
        # ❌ 看不到 self.balance
        # ❌ 看不到 cls.bank_name
        # ❌ 看不到 cls.interest_rate
# -----------------------------------------------------------------------
# 工厂函数
# -----------------------------------------------------------------------
"""
Python 中的工厂函数是一个创建并返回其他对象的函数。它通常用于根据不同的输入或条件返回不同类型的对象，而不需要直接调用类的构造函数。
工厂函数是一种创建并返回对象的函数，通常用于封装对象的创建逻辑，提供更灵活、更清晰的实例化方式。
工厂函数是一个函数，它：
创建并返回对象（通常是类的实例）
封装了对象的创建逻辑
可以根据不同的参数返回不同类型的对象
"""
# 示例1:
class Circle:
    def __init__(self,radius):
        self.radius = radius

    def draw(self):
        return f"绘制圆形，半径：{self.radius}"

class Square:
    def __init__(self,side):
        self.side = side
    def draw(self):
        return f"绘制正方形，边长{self.side}"

class Traiangle:
    def __init__(self,base,height):
        self.base = base
        self.height = height
    def draw(self):
        return f"绘制三角形，底：{self.base},高：{self.height}"

# 工厂函数
def shape_factory(shape_type,**kwargs):
    """创建形状对象的工厂函数"""
    if shape_type =='circle':
        return Circle(kwargs.get('radius'))
    elif shape_type == 'square':
        return  Square(kwargs.get('square'))
    elif shape_type =='triangle':
        return  Traiangle(kwargs.get('base'),kwargs.get('height'))
    else:
        raise ValueError(f"未知的形状类型：{shape_type}")
# 使用工厂函数
cirle = shape_factory("circle",radius=5)
print(cirle.draw())
square = shape_factory("square",square=10)
print(square.draw())
triangle = shape_factory("triangle",base=30,height=50)
print(triangle.draw())

#示例2：工厂方法2
# --------------------------------------------------------------
class Person2:
    def __init__(self,name,age):
        self.pname = name
        self.page = age

    @classmethod
    def create_from_birthyear(cls,name,birthyear):
        # 使用类方法作为替代构造函数
        current_year = 2026
        age = current_year - birthyear
        # cls()创建新实例
        return cls(name,age)

# 使用
personinstance = Person2.create_from_birthyear('Mayer',2001)
print(f"工厂方法2：创建实例：{personinstance.pname}的年龄为：{personinstance.page}")


# ---------------------------------------------------------------
# ** 表示解包字典
# 用于收集函数调用时传入的所有关键字参数
# 将这些参数打包成一个字典传递给函数
# ---------------------------------------------------------------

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

# ------------------------------------------------------------
# 与位置参数、默认参数结合
# -----------------------------------------------------------
def function_with_all_param_types(a,b = 10,*args,**kwargs):
    """
      a: 位置参数
      b: 默认参数
      *args: 可变位置参数
      **kwargs: 可变关键字参数
      """
    print(f"a = {a},b={b}")
    print(f"args = {args}")
    print(f"kwargs = {kwargs}")
    print("-"* 30)

# 调用示例
function_with_all_param_types(1)
function_with_all_param_types(1,2)
function_with_all_param_types(1,2,3,4,5,6,7,8)
function_with_all_param_types(1,2,3,4,5,6,7,8,9,10,name="张三",age = 40,city ='北京')
function_with_all_param_types(1,b=20,extra1 ="value1",extra2 = "value2")

# ------------------------------------------------------------------
# 参数验证与默认值
# ------------------------------------------------------------------

def create_person(**kwargs):
    #创建人员信息，带有参数验证和默认值
    defaults ={
        'name':'Mayer',
        'age':0,
        'gender':'male',
        'country':'中国',
        'city':'北京'
    }




























