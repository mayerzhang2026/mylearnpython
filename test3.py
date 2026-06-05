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

travel =['sanya','guilin','lijiang','kunming','wulumuqi','chengdu']
print(travel)
print(f"临时顺序排列:{sorted(travel)}")
print(f"验证原来的顺序是否改变：{travel}")
print(f"按照与字母顺序相反打印：{sorted(travel,reverse=True)}")
print(f"验证原来的顺序是否改变：{travel}")

travel.reverse()
print(f"reverse修改列表顺序：{travel}")

travel.reverse()
print(f"reverse恢复列表顺序：{travel}")

travel.sort()
print(f"使用sort函数排序{travel}")
travel.sort(reverse=True)
print(f"使用sort函数修改列表反向排序{travel}")



