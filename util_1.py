
from datetime import date
from datetime import datetime

# 日期工具函数
def datenow():
    today_date = date.today()
    # 2026-06-08
    print(today_date)

    now_date = datetime.now()
    # 2026-06-08 18:58:00.021974
    print(now_date)
    # 2026-06-08
    print(now_date.strftime("%Y-%m-%d"))
    # 2026/06/08
    print(now_date.strftime("%Y/%m/%d"))
    # 2026年06月08日
    print(now_date.strftime("%Y年%m月%d日"))
    # 26-06-08
    print(now_date.strftime("%y-%m-%d"))
# 调用
datenow()
# --------------------------------------------------------
# tuple转json格式

def tuple_to_json(tuple_data,keys):
    # 内置函数，len(),所有内置函数在builtins模块，print(dir(__builtins__))查看
    if len(tuple_data) != len(keys):
        raise ValueError("元组和键的数量长度不一致")

    for key,i in zip(keys,tuple_data):
        print(f"{key}---------------{i}")
    return dict(zip(keys,tuple_data))

keys = ['username', 'password', 'register_date']
tuple_data = (1,2,3)
user_dict = tuple_to_json(tuple_data,keys)
print(user_dict)


