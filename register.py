import json
from pathlib import Path

from datetime import date
from datetime import datetime


def is_not_empty(s):
    return bool(s and s.strip())


# json.dumps()无法直接序列化date对象
# 获取今日日期
def dete_today():
    today_date = date.today()
    return today_date.strftime('%Y-%m-%d')


# 转换为json
def tuple_to_json(tuple_data, keys):
    # 内置函数，len(),所有内置函数在builtins模块，print(dir(__builtins__))查看
    if len(tuple_data) != len(keys):
        raise ValueError("元组和键的数量长度不一致")
    return json.dumps(dict(zip(keys, tuple_data)))
    # return dict(zip(keys, tuple_data))


# 转换为字典
def tuple_to_dict(tuple_data, keys):
    # 内置函数，len(),所有内置函数在builtins模块，print(dir(__builtins__))查看
    if len(tuple_data) != len(keys):
        raise ValueError("元组和键的数量长度不一致")
    return dict(zip(keys, tuple_data))


# 用户注册系统:此方法体验不友好
# def register():
#     while True:
#         username_1 = input('请输入你的姓名\n').strip()
#         if not is_not_empty(username_1):
#             print("用户名不能为空，请重新输入：")
#             continue
#         pass_1 = input('请输入你的密码：\n').strip()
#         if not is_not_empty(pass_1):
#             print("密码不能为空，请重新输入：")
#             continue
#         break
#
# register()

# 方法2：
def register_2():
    while True:
        username_2 = input("请输入你的用户名：").strip()
        if not is_not_empty(username_2):
            print("用户名不能为空，重新输入：")
            continue
        break

    while True:
        pass_2 = input("请输入你的密码：").strip()
        if not is_not_empty(pass_2):
            print("密码不能为空，重新输入：")
            continue
        break
    register_time = dete_today()
    return username_2, pass_2, register_time


# def wirtetofile():
#     user_file = Path("username.txt")
#     with open(user_file, mode='a', encoding='utf-8') as f:
#         f.write(str(register_2()))
#     print("恭喜您，注册成功")
# wirtetofile()

# 读取用户文件中的已存在用户
def read_users():
    read_user_file = Path('user_file.json')
    if not read_user_file.exists():
        return []
    else:
        try:
            with open(read_user_file, 'r', encoding='utf-8') as f:
                exits_users = json.load(f)
            #     处理读取的文件上的数据
            if exits_users is None:
                return []
            elif isinstance(exits_users, list):
                return exits_users
            else:
                return list(exits_users)
        except Exception as e:
            print(f"读取文件错误：{e}")
            return []


# 以json格式写入json文件
def wirte_asjson_to_file():
    tuple_data = register_2()
    keys = ['user_name', 'passowrd', 'register_time']
    dict_str = tuple_to_dict(tuple_data, keys)
    user_path_2 = Path('user_file.json')
    print(dict_str)
    # 先读取用户文件中的已有用户
    users = read_users()
    # 并在已有用户的基础上添加新的user
    users.append(dict_str)
    # w覆盖
    with open(user_path_2, 'w', encoding='utf-8') as f:
        json.dump(users, f, ensure_ascii=False, indent=2)

# 调用
wirte_asjson_to_file()












