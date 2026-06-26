import json
from os.path import exists
from pathlib import Path


class UserInfo:

    def __init__(self, file=Path('user_file.json')):
        self.user_file = file
        self._index = {}

    def read_users(self):
        if self.user_file is None:
            return []
        else:
            try:
                with open(self.user_file, 'r', encoding='utf-8') as f:
                    user_data = json.load(f)
                if user_data is None:
                    return []
                elif isinstance(user_data, list):
                    return user_data
                else:
                    return list(user_data)
            except Exception as e:
                print(f"读取文件出错{e}")
                return e

    """为json文件建立索引"""

    def build_index(self):
        users = self.read_users()
        if len(users) > 0:
            self._index = {u['user_name']: u for u in users}
            return self._index

    def search_user(self, username):
        return self._index.get(username)

    def add_users(self, username, password, register_time):
        if username in self._index:
            print("抱歉，用户已存在，请直接登录")
        else:
            exist_users = self.read_users()
            new_user = dict(user_name=username, passowrd=password, register_time=register_time)
            exist_users.append(new_user)
            with open(self.user_file, 'w', encoding='utf-8') as f:
                json.dump(exist_users, f, ensure_ascii=False, indent=2)
            """更新索引"""
            self.build_index()

    def update_users(self,username,newpass):
        # 此处没有考虑是否为空的一些判断
        # 读取用户表，此处可能返回空列表
        users = self.read_users()
        # 搜索索引，找到待修改用户
        update_user = self.search_user(username)
        # 更新该用户密码
        update_user['passowrd'] = newpass
        # 在用户表中，通过索引修改这个用户
        for idx,auser in enumerate(users):
            if auser['user_name'] == username:
                users[idx] = update_user
                break
        # 写入
        with open(self.user_file, 'w', encoding='utf-8') as f:
            json.dump(users, f, ensure_ascii=False, indent=2)
        print(f"更改密码成功")




userinfo = UserInfo()
indexdict  = userinfo.build_index()
#
#
# print(userinfo.read_users())

# print(userinfo.search_user('JieHa'))
# userinfo.add_users('JieHa', '50', '1971-02-10')
# print(userinfo.search_user('JieHa'))


userinfo.update_users('JieHa','lijiehao19909999999')

userinfo_2 = UserInfo()
print(f"另一个用户表")
print(userinfo_2.read_users())
