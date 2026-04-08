# 1.
# l = []
# for i in range(2000, 3201):
#     if (i % 7 == 0) and (i % 5 != 0):
#         l.append(i)
# print(l)
#
# l = [i for i in range(2000, 3201) if (i % 7 == 0) and (i % 5 != 0)]
# print(l)
from http.client import responses

# 3.
# n = int(input("请输入正整数："))
# result_dict = {}
# for i in range(1, n + 1):
#     result_dict[i] = i * i
# print(result_dict)
#
# result_dict = {i: i * i for i in range(1, n + 1)}
# print(result_dict)
#
# result_dict[i] = i * i
# print(result_dict)

# b = {i :i*i for i in range(1,n+1)}
# print(b)


# 1.定义变量 name、age，打印一句话：我的名字是xx，年龄xx
# def func(name,age):
#     print(f"我的名字是{name}，年龄{age}")
#
# func("dami",18)
# func("binbin",99)

# 2.新建一个列表 users = ["tom", "jerry", "test"]，遍历打印每一项
# users = ["tom", "jerry", "test"]
# for users in users:
#     print(users)

# 3.新建字典 user = {"name":"test", "token":"abc123"}，取出 token 并打印
# user = {"name":"test", "token":"abc123"}
# print(user.get("token"))
# print(user["token"])

# 4.写 if 判断：如果分数 > 60 打印及格，否则不及格
# score= int(input("请输入你的分数："))
# if score >=60:
#     print("及格")
# else:
#     print("不及格")

# 5.写 for 循环，打印 1~10 的数字
# for i in range(1,11):
#     print(i)

# 6.写一个函数 add(a, b)，返回 a+b 的结果
# def add(a,b):
#     print(a+b)
#
# add(1,3)

# 7.写函数 get_token(data)，传入字典，返回里面的 "token"
# user = {
#     "name": "zhangsan",
#     "token": "abcd1234xyz",
#     "age": 20
# }
# def get_token(data):
#     return data["token"]
# token=get_token(user)
# print(token)

# 8.用 try-except 捕获除零错误
# try:
#     a = 10/0
# except  ZeroDivisionError:
#     print("除数不能为0")

# 把字符串 '{"code":0,"msg":"success"}' 转成字典（json）
# import json
# s = '{"code":0,"msg":"success"}'
# d = json.loads(s)
# print(d)
# print(type(d))

# 10.把字典 {"a":1,"b":2} 转成 json 字符串
# d = {"a":1,"b":2}
# s = json.dumps(d)
# print(s)
# print(type(s))

# 定义两个变量 a = 10，b = 20，交换它们的值并打印。
# a = 10
# b = 20
# a,b=b,a
# print(a,b)

# 输入一个数字，判断它是正数、负数还是 0。
# num = int(input("输入一个数字:"))
# if num >0:
#     print("正数")
# elif num<0:
#     print("负数")
# else:
#     print("0")

# 循环 1~50，打印其中所有偶数。
# for i in range(1,51):
#     if i%2==0:
#         print(i)
#
# for i in range(2,51,2):
#     print(i)

# 写一个函数 is_even(n)，传入数字，偶数返回 True，奇数返回 False。
# def is_even(n):
#     if n %2 ==0:
#         print("偶数 True")
#     else:
#         print("奇数 False")
# is_even(102134)

# 有列表 nums = [1,3,5,7,9]，求里面所有数字的平均值。
# nums = [1,3,5,7,9]
# nums2 = sum(nums)
# count= len(nums)
# print(nums2/count)

# 定义字典 info = {"id": 1001, "name": "zhangsan"}，循环打印所有 key 和 value。
# info = {"id": 1001, "name": "zhangsan"}
# for key,value in info.items():
#     print(f'key:{key},value:{value}')

# 写一段代码，判断一个字符串是否为空。


# 把列表 [1,2,3,4,5] 倒序输出。
# a =  [1,2,3,4,5]
# a.reverse()
# print(a)

# 写函数 max_num(a,b,c)，返回三个数里最大的那个。
# def max_num(a,b,c):
#     return min(a,b,c)
# print(max_num(14,5,2))

# 定义字符串 s = "Hello, Python!"，分别打印它的长度、第一个字符、最后一个字符。
# s = "Hello, Python!"
# print(len(s))
# print(s[0])
# print(s[-1])

# 导入 requests，发送 GET 请求到 http://httpbin.org/get，打印响应文本
import requests
# url = "http://httpbin.org/get"
# response = requests.get(url)
# print(response.text)

# 发送 POST JSON 请求，传入 {"username":"test", "password":"123456"}
url = "http:s//httpbin.org/post"
data = {"username":"test", "password":"123456"}
response = requests.post(url,json=data)
print(response.text)

# 从接口响应中提取 token，并存入变量
