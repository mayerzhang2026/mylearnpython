class Demo:
    pass

# 添加一个函数对象
Demo.some_func = lambda self: "hello"

obj = Demo()

# Python 内部转换
print("直接访问属性字典中的值:")
print(f"  Demo.__dict__['some_func']: {Demo.__dict__['some_func']}")
print(f"  类型: {type(Demo.__dict__['some_func'])}")  # <class 'function'>

print("\n通过实例访问时的转换:")
print(f"  obj.some_func: {obj.some_func}")
print(f"  类型: {type(obj.some_func)}")  # <class 'method'>




# ------------------------------------------------------------------
# __dict__
# __dict__是python对象的属性字典，存储对象的所有属性（包括方法）

class Demo2:
    # 类属性
    class_attr = "类属性"
    def __init__(self,name):
        self.name = name
    def shili_method(self):
        return "实例方法"

# 查看类的__dict__
print("Demo2.__dict__的类型：",type(Demo2.__dict__))
print("Demo2.__dict__的内容：",)
for key,value in Demo2.__dict__.items():
    print(f"{key}: {value}")


