from pathlib import Path

# file_text_contents = Path('D:\learnpython\learnpython\pi_digits.txt').read_text()
"""
1.路径使用正斜杠：Path('D:/learnpython/learnpython/pi_digits.txt').read_text().rstrip()
2.使用原始字符串（raw string）：Path(r'D:\learnpython\learnpython\pi_digits.txt').read_text().rstrip()
3.使用双反斜杠：Path('D:\\learnpython\\learnpython\\pi_digits.txt').read_text().rstrip()
4.使用 pathlib 的路径拼接（最推荐）：
1）使用 / 操作符拼接路径：Path('D:') / 'learnpython' / 'learnpython' / 'pi_digits.txt'
2）# 或者使用 Path 的 joinpath 方法：path = Path('D:').joinpath('learnpython', 'learnpython', 'pi_digits.txt')
5.# 使用相对路径（如果文件在当前工作目录）：path = Path('pi_digits.txt')

空格 
制表符 \t
换行符 \n
回车符 \r
换页符 \f
垂直制表符 \v


"""
file_text_contents_rstrip = Path(r'D:\learnpython\learnpython\pi_digits.txt').read_text().rstrip()
# print(file_text_contents)
print(file_text_contents_rstrip)
lines =  file_text_contents_rstrip.splitlines()
for line in lines:
    print(line)

# ------------------------------------------------------
contents_a = Path('pi_million_digits.txt').read_text()
print(contents_a)
pi_string = ''
lines_a = contents_a.splitlines()
for line_a in lines_a:
    pi_string+=line_a.lstrip()
    # print(f"此时：{pi_string}")
# birthday = input(f"please input your birthday:mmddyy:")
# if birthday in pi_string:
#     print(f"your birthday in pi")
# else:
#     print(f"your birthday not appear in pi")

# --------------------------------------------------------
contents_b = Path('pi_million_digits.txt').read_text()
clean_b = ''.join(contents_b.split())
contents_write_b = Path('write_pi_million_digits.txt')
contents_write_c =Path('write_pi.txt')
contents_write_d = Path('write_pi_million_digits2.txt')
contents_write_b.write_text(contents_b)
contents_write_c.write_text(pi_string)
contents_write_d.write_text(clean_b)
print(contents_b==pi_string)



