# name = "binbin"
# age = 18
# print("%s的年龄是%d"%(name,age))
# info = (name,age)
# print(type(info))
# print("%s的年龄是%d"%info)

# s1 = {"1,2,3,4,5,6","2","3","5"}
# print(s1)

#
# print(10+10)
# print(eval("10"+"10"))
# print(eval("10+10"))
import copy

import pytest

# from start_pythonwin import app

# li = [1,2,3,[4,5,6]]
# li2 = copy.copy(li)
# print( "li",li)
# print("li2",li2)
#查看内存地址
# print("li内存地址",id(li))
# print("li2内存地址",id(li2))
# # 内存地址不一样 说明 不是同一个对象
# li.append(8)
# # print( "li",li)
# # print("li2",li2)
# li[3].append(7)
# print( "li",li)
# print("li2",li2)
# print("li内存地址",id(li[3]))
# print("li2内存地址",id(li2[3]))

# 浅拷贝：外层的内存地址不同，但是内层的内存地址相同
# 优点：拷贝速度快，占用空间少，拷贝效率高

# 深拷贝：外层和内层内存地址都相同
# li = [1,2,3,[4,5,6]]
# li2 = copy.deepcopy(li)
# print("li内存地址",li,id(li))
# print("li2内存地址",li2,id(li2))
# li.append(8)
# print("li内存地址",li,id(li))
# print("li2内存地址",li2,id(li2))
# li[3].append(88)
# print("li内存地址",li[3],id(li[3]))
# print("li2内存地址",li2[3],id(li2[3]))


# set = {1,2,3,4,5,6,7,8,9,10}
# print(set,"\n内存地址：",id(set))
# set.remove(3)
# print(set)

# n = 10
# print(n,id( n))
# n = 20
# print(n,id( n))
#
# n = "user"
# print(n,id( n))
# n = "hello"
# print(n,id( n))
#
# n = (1,2,"3")
# print(n,id( n))
# n = (1,2,3)
# print(n,id( n))

# 函数
# def login():
#     print("这是登录函数")
#     print("===========")
# login()
#
#
# def hello():
#     print("hello,你好")
# hello()

# 返回值
# def buy():
#     return "买买买" # 返回多个值以元组的形式返回给调用者
#     return 20 # 函数中return后面的代码不会执行
# buy()
# print(buy())
# 函数中遇到return，表示函数结束，不会继续执行

"""
return和print的区别：
return表示此函数结束，print会一直执行
return是返回计算值，print是打印结果

"""
# def add():
#     a = 1
#     b = 2
#     # return a+b
#     print(a+b)
# add()
"""
参数
定义格式：
def 函数名（形参a，形参b）：
    函数体
    ...（如a=1,b=2）
调用格式：
函数名（实参1，实参2）
"""
# def abc(a, b):  # a 和 b 就是 形参
#     c= a + b
#     return c
# print(abc(1,2))
"""
函数参数
1.必备参数（位置参数）：
    含义：传递和定义参数的顺序及个数必须一致
    格式：def func(a,b)：
2.默认参数
    含义：为参数提供默认值，调用函数时可以不传该默认参数的值
    注意：所有的位置参数必须出现在默认参数前，包括函数定义和调用
    设置默认值，没有传值会根据默认值来执行代码，传了值根据传入的值来执行代码
    格式：def func(a=12):
3.可变参数
    含义：传入的值的数量是可以改变的，可以传入多个，也可以不传
    注意：以元组的形式接收
    格式：def func(*args):
4.关键字参数
    注意：以字典的形式接收
    格式：def func(**kwargs):
    作用：可以扩展函数的功能
"""
# def func(name,age,sex):
#     print(name,age,sex)
# func("张三","李四","王五")

# def func(b,a=12):
#     print(b,a)
# func(1,a=12)
# func(123,234)

# def func(*args):
#     print(args)
# func(1,2,3,"蜡笔小新")

# def func(**kwargs):
#     print(kwargs)
# func(a="binbin",age=19)

# def study():
#     print("学习")
#
# def course():
#     study()
#     print("python课程")
#
# # study()
# course()


# 嵌套定义
# 含义：在一个函数中定义另一个函数
# def study(): # 外函数
#     print("学习")
#     def course(): # 内函数
#         print("python基础") # 不要在内层函数中调用外层函数，会陷入死循环，直到超过递归的最大深度
#     course() # 注意：缩进，定义和调用时同级的，调用如果在定义里面则永远调用不到
#
# study()


# 作用域
# 指的是变量生效的范围，分为两种，局部作用域和全局作用域
#全局变量：函数外部定义的变量，在整个文件中都是有效的
# a = 10 # 全局变量
# def est1():
#     print("这是test1的值:",a)
#
# def est2():
#     a = 20 # 局部变量
#     print("这是test2的值:",a)
#
# est1()
# est2()
# 局部变量
# 函数内部定义的变量，只在函数内部有效
# def funa():
#     global ad
#     ad = 1002
#     print("这是funa的值:",ad)
#
# funa()
#
# # global 变量名
#
# print(ad)
# name = "1"
# def study():
#     global name
#     name = "python基础"
#     print(f"我正在努力学习{name}")
#
# study()
# print(name)
#
# def work():
#     print(name)
# work()

# global关键字可以对全局变量进行修改，也可以在局部作用域中声明一个全局变量，但是要先调用函数才能使用全局变量name



# def add():
#     s = 0
#     for i in range(0,101):
#         s +=i
#     print(s)
# add()
# #
# # for i in range(0,101):
# #     print(i)
#
#
#
# print(sum(range(0,101)))
# def add2(n): # 要累加到第n项
#     if n == 1:
#         return 1
#     # 如果不是1，重复执行累加并返回结果
#     return n + add2(n-1)
# print(add2(5))
# 5 + (4 + (3 + (2 + (1)))) = 15

# 斐波纳契数列：
# 1,1,2,3,5,8,13...
# 规律：从第三项开始，每一项都等于前两项之和，即 n = (n-2)+(n-1) n--当前项，n-1--前一项，n-2--前前一项

# def fib(n):
#     if n == 1 or n == 2:  # 这里的出口有两个，因为它是前两项之和
#         return 1
#     # 递归调用：前一项 + 前前一项
#     return fib(n - 1) + fib(n - 2)
#
# print(fib(6))  # 结果是 5

# 装饰器
# def est02():
#     print("发送信息")
#
# def est(fn):
#     print("开始注册")
#     print("登录")
#     fn() # 调用要传入的函数
# est(est02)


# 1. 先定义这个“装饰器”（主管）
# def logger(fn):
#     def wrapper():
#         print("--- 执行前：记录日志 ---")
#         fn()  # 执行原本的小弟
#         print("--- 执行后：清理战场 ---")
#     return wrapper
#
# # 2. 给小弟戴上“帽子”
# @logger
# def say_hello():
#     print("说声：你好！")
#
# # 3. 正常调用小弟
# say_hello()

# def login(fn):
#     def wrapper():
#         print("---注册---")
#         fn()
#         print("---登录---")
#     return wrapper
#
# @login
# def login_login():
#     print("我是实参")
# login_login()
#
import os # 用于文件和目录操作
import logging # 用于记录日志信息
'''
1.程序调试
2.了解软件程序运行情况是否正常
3.软件程序运行故障分析与问题定位
级别
'''
# logging.debug("我是debug")
# logging.info("我是info")
# logging.warning("我是warning")
# logging.error("我是error")
# logging.critical("我是critical")

# logging默认的level就是warning，只会显示级别大于等于warning的日志信息
# logging.basicConfig() # 配置root logger 的参数
# 1. filemane:指定日志文件的文件名。日志存放位置
# 3. level：指定日志显示级别，默认是warning
# 4.format: 指定日志信息的输出格式
logging.basicConfig(filename="log.log",filemode="a",level=logging.INFO,format="%(levelname)s:%(asctime)s\t%(message)s")
# logging.basicConfig(filename="log.log",filemode="a",level=logging.INFO,format="%(levelname)s:\t%(asctime)s")
logging.debug("debug")
logging.info("info")
logging.warning("warning")
logging.error("error")
logging.critical("critical")