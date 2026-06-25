
#函数装饰器是一个接收函数作为参数并返回一个新函数的高阶函数。它可以在不修改原函数代码的情况下，为函数添加额外功能。
"""
函数装饰器是Python中一个非常强大和有用的特性，它允许在不修改原函数代码的情况下，给函数增加新的功能。装饰器本质上是一个函数，它接受一个函数作为参数，并返回一个新的函数。
下面我将从基本概念开始，逐步讲解如何创建和使用装饰器，包括带参数的装饰器和类装饰器。
1.基本装饰器
首先，我们来看一个最简单的装饰器例子，它会在函数执行前后打印一些信息。

2.使用@语法糖
在Python中，我们可以使用@符号来应用装饰器，这是一种更简洁的写法。

3.装饰器带参数
有时候我们需要装饰器本身可以接受参数，这样我们可以根据参数的不同来调整装饰器的行为。

4.使用类作为装饰器
除了函数，类也可以被用来创建装饰器。类装饰器通常通过实现__call__方法来实现。

5.多个装饰器
一个函数可以同时使用多个装饰器，它们的应用顺序是从下往上（或从内到外）。

6.使用functools.wraps
在定义装饰器时，最好使用functools.wraps来保留原函数的元信息（如函数名、文档字符串等）。

"""
from operator import add

# @decorator()
# def function():
#     pass

# # 等价于

# def function():
#     pass
# function = decorator(function)
"""
my_decorator(say_hello) 的返回值会被赋值给 say_hello 这个变量名。

在这个例子中，my_decorator 返回的是内部定义的 wrapper 函数对象，而不是调用 wrapper() 的结果。
因为如果写成 return wrapper()，那么 wrapper() 会立即执行，并返回 None（因为 wrapper 里没有 return 语句），这样 say_hello 就会变成 None，后续就无法作为函数调用了。

返回 wrapper 函数对象后，say_hello 就指向了 wrapper。当你调用 say_hello() 时，实际执行的是 wrapper 内部的逻辑：先打印“函数执行前”，再调用原来的 func()（即原始的 say_hello），最后打印“函数执行后”。这样就实现了装饰效果。

总结：返回 wrapper 函数而不是调用它，是为了让装饰后的名字仍然是一个可调用的函数对象，从而能够包装原函数的行为。
"""
# --------------------------------------------------------------------------
# 1.定义1个装饰器
def my_decorator(func):
    def wrapper():
        print("函数执行前")
        func()
        print("函数执行后")
    return wrapper

# 2.使用装饰器
@my_decorator
def say_hello():
    print("Hello!")

# 3.调用函数
say_hello()
# -----------------------------------------------------------------------------------------
"""
@MyDecorator 这个语法等价于
say_hello = MyDecorator(say_hello)
执行步骤：

Python 看到 @MyDecorator，知道要把下面的函数 say_hello 传递给 MyDecorator 类

调用 MyDecorator(say_hello) → 这会执行 __init__(self, func)，其中 func 就是原来的 say_hello 函数

__init__ 内部将原始函数保存到 self.func

MyDecorator(say_hello) 返回一个 MyDecorator 类的实例对象

这个实例对象被赋值给变量名 say_hello

所以装饰完成后，say_hello 不再是一个普通函数，而是一个 MyDecorator 实例。

"""
# -----------------------------------------------------------------------------------------
class MyDecorator:
    def __init__(self, func):
        # self.func = func  # 保存原始函数
        self.funcc = func  # 保存原始函数
    def __call__(self, *args, **kwargs):
        print("装饰器前置操作")
        # result = self.func(*args, **kwargs)  # 调用原始函数
        result = self.funcc(*args, **kwargs)  # 调用原始函数
        print("装饰器后置操作")
        return result


@MyDecorator
def say_hello(name):
    print(f"Hello {name}")

say_hello("Alice")


# --------------------------------------------------------------------------
"""
# 在装饰器中看到 *args 和 **kwargs，它们的核心作用是让包装函数 wrapper 能够接受 任意数量、任意类型 的参数，然后把这些参数原封不动地传递给原函数 func。
#在装饰器中使用 *args, **kwargs 的目的
# 装饰器要修饰的函数千差万别，参数个数、参数类型都不确定。如果 wrapper 的形参写死了几个固定参数，那么当被装饰的函数参数不匹配时就会报错。
# 为了 通用性，我们让 wrapper 用 *args, **kwargs 接收 所有 传入的参数，然后再用同样的语法把它们 解包 传递给内部的 func。
# 装饰带参数的函数
# *args 与 **kwargs 是什么？
# 它们是 Python 中的 可变参数 写法，用于处理不确定数量的参数：

# *args：接收任意多个     位置参数（positional arguments） ， 并打包成一个 元组。
# **kwargs：接收任意多个    关键字参数（keyword arguments），  并打包成一个 字典。

关键字参数（Keyword Arguments）:
特点：调用时明确写出形参名和值，格式为 param=value，可以不按照函数定义的参数顺序。
写法：func(param1=value1, param2=value2, ...)

位置参数（Positional Arguments）
特点：只提供值，不指定参数名，按照函数定义中参数的顺序依次匹配。
写法：func(value1, value2, ...)



类型	        调用写法	                   匹配依据	              是否指定参数名	           顺序要求
位置参数	   func(1, 2)	               按位置	                 否	                必须与函数定义顺序一致
关键字参数	func(a=1, b=2)	           按参数名	                 是	                  可以任意顺序
"""

"""
def demo(*args, **kwargs):
    print("args:", args)      # 元组
    print("kwargs:", kwargs)  # 字典
demo(1, 2, 3, name="Alice", age=25)
# 输出：
# args: (1, 2, 3)
# kwargs: {'name': 'Alice', 'age': 25}

"""
# --------------------------------------------------------------------------
def timer(func):
    def wrapper(*args,**kwargs):
        import time
        start = time.time()
        result = func(*args,**kwargs)
        end = time.time()
        print(f"函数{func.__name__}执行耗时：{end-start:.4f}秒")
        return result
    return wrapper

@timer
def calculate_sum(n):
    return sum(range(n))

print(calculate_sum(10000))

# ------------------------------------------------------------------------
#带参数的装饰器
# ------------------------------------------------------------------------
"""
目标：我们想要一个可以指定重复次数的装饰器，比如重复执行某个函数多次。
首先，repeat 是一个装饰器工厂，它接收一个参数 times，然后返回一个装饰器（也就是返回一个函数，这个函数将用来装饰目标函数）。
decorator 是真正的装饰器，它接收一个函数 func 作为参数（就是我们要装饰的函数）。
在 decorator 内部，我们定义了一个包装函数 wrapper，它负责执行 times 次 func，并返回最后一次的结果。
最后，repeat 返回 decorator。
当我们使用 @repeat(times=3) 时，实际上发生了以下步骤：
调用 repeat(times=3)，返回 decorator 函数。
然后，将这个返回的 decorator 应用到 greet 函数上，即 greet = decorator(greet)。
现在，greet 实际上已经变成了 wrapper 函数。当我们调用 greet("Alice") 时，实际上是在调用 wrapper("Alice")，而 wrapper 内部会循环3次调用原来的 greet 函数。
注意：这个装饰器有一个问题，它只返回最后一次调用的结果。如果被装饰的函数没有返回值，那么循环3次后，result 会是 None，然后返回 None。如果函数有返回值，那么前两次的返回值会被覆盖，只保留最后一次的返回值。

装饰器工厂：repeat(times) 是一个函数，接收参数，返回真正的装饰器 decorator

装饰器：decorator(func) 接收要装饰的函数，返回包装函数 wrapper

包装函数：wrapper(*args, **kwargs) 实际被调用的函数，它包含额外的逻辑（重复执行）

闭包作用：wrapper 可以访问外层函数的变量 times 和 func，即使外层函数已经执行完毕

"""
def repeat(times):
    """装饰器工厂：返回一个装饰器"""
    def decorator(func):
        def wrapper(*args,**kwargs):
            for _ in range(times):
                result = func(*args,**kwargs)
            #     仅返回最后一次调用的结果
            return result
        return wrapper
    return decorator

@repeat(times=3)
def greet(name):
    print(f"Hello,{name}")
    return 0

greet("Alice")
# -----------------------------------------------------------------------
# 改进
# -----------------------------------------------------------------------
def repeat(times):
    def decorator(func):
        def wrapper(*args,**kwargs):
            results = []
            for _ in range(times):
                results.append(func(*args,**kwargs))
            return results
        return wrapper
    return decorator


# ------------------------------------------------------------------------
# 类装饰器
# 类装饰器有两种主要形式：
#
# 类作为装饰器工厂，返回一个装饰器函数（通常是一个类实例，该实例可调用）
#
# 类作为装饰器，直接装饰函数或类。
#
# 我们分别来看这两种形式，并介绍常用的使用方法。
#
# 第一种：类作为装饰器（装饰函数）
# 这类装饰器通过类的__call__方法来实现装饰器功能。当装饰一个函数时，实际上是将函数作为参数传入类的构造函数，然后返回一个可调用对象（实例），当调用原函数时，实际上调用的是该实例的__call__方法。
#
# 第二种：类装饰器装饰类（较少见，但也可以）
# 这里我们主要讨论装饰函数的情况。
# ------------------------------------------------------------------------

class CountCalls:
    def __init__(self,func):
        self.cfunc = func
        self.ccalls = 0

    def __call__(self, *args, **kwargs):
        self.ccalls += 1
        print(f"第{self.ccalls}次调用{self.cfunc.__name__}")
        return self.cfunc(*args,**kwargs)

@CountCalls
def say_hello():
    print("Hello!")

say_hello()
say_hello()
say_hello()

# ---------------------------------------------------------------------
# 多个装饰器
# ---------------------------------------------------------------------
def decorator1(func):
    def wrapper():
        print("装饰器1-前")
        func()
        print("装饰器1-后")
    return wrapper

def decorator2(func):
    def wrapper():
        print("装饰器2 - 前")
        func()
        print("装饰器2 - 后")
    return wrapper

@decorator1
@decorator2
def my_function():
    print("原函数")

my_function()
# 输出：
# 装饰器1 - 前
# 装饰器2 - 前
# 原函数
# 装饰器2 - 后
# 装饰器1 - 后
# ---------------------------------------------------
# 类装饰器
# ---------------------------------------------------
"""
类装饰器是一个接收类作为参数并返回修改后的类的装饰器。它使用类来实现装饰器功能，通常通过实现__init__ 和__call__方法。
"""
class ClassDecorator:
    def __init__(self,cls):
        """初始化，接收被装饰的类"""
        self.cls = cls

    def __call__(self, *args, **kwargs):
        """当装饰后的类被实例化时调用"""
        return isinstance

@ClassDecorator
class MyClass:
    pass

# 等价于
MyClass = ClassDecorator(MyClass)
# -------------------------------------------------------

# 示例1：添加类属性/方法
class AddAttributes:
    """添加额外属性和方法的装饰器"""
    def __init__(self,wrapped_cls):
        # 参数	指向      使用场景	    装饰器
        # self	类的实例	实例方法	无或@staticmethod
        # cls	类本身	类方法	@classmethod
        self.ccls = wrapped_cls
        # 添加类属性
        # 等同于self.ccls.version="1.0.0"
        wrapped_cls.version = "1.0.0"
        # 等同于self.ccls.author="system"
        wrapped_cls.author = "system"
        # 添加类方法
        """
        lambda是创建匿名函数的快捷方式
        
        def add(a,b):
            return a+b
        
        等价于
        add = lambda a,b : a + b
        
        对于实例方法，需要self参数：
        normal_method = lambda self :self.name.upper()
        ----------------------------------------------
        class Person2:
            pass
        # 添加方法时必须有self参数
        Person2.say_hello = lambda self : f"Hello ,I am {self.name}"
        
        p2 = Person2()
        p2.name = "Mayer"
        # Hello ,I am Mayer
        print(p2.say_hello())    
        --------------------------------------------
        class Myclass:
            # 类属性
            version = "2.0.0"
        # cls 指向Myclass 这个类对象
        # Myclass
        print(Myclass.__name__)
        # 2.0.0
        print(Myclass.version)
        # 在方法中访问
        Myclass.get_info = lambda self:f"{self.__class__.__name__}v{self.__class__.version}"
        
        obj = Myclass()
        # MyClass v2.0.0
        print(obj.get_info())

        """
        wrapped_cls.get_info  = lambda self :f"{wrapped_cls.__name__}v{wrapped_cls.version}"
        wrapped_cls.get_info_a = lambda self: f"{self.ccls.__name__}v{self.ccls.version}"

    def __call__(self, *args, **kwargs):
        return self.ccls(*args,**kwargs)
@AddAttributes
class User:
    def __init__(self,name):
        self.cname = name
    # def dost(self):
    #     print(f"{self.__class__}")

user = User("Alice")
print(user.version)
print(user.author)
print(user.get_info())
# print(user.dost())


















































