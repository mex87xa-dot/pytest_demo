"""
类的三要素
1.类名
2.属性：对象的特征描述，用来说明是什么样子的
3.方法：对象具有的功能（行为），用来说明能够做什么
举例：
类名：人类
属性：身高、体重、年龄
方法：走路、说话、学习
举例：
类名：洗衣机
属性：长、宽、高
方法：洗衣服、干洗
"""
from os import name


# 定义类：class 类名:
# class Washer:
#     height = 800 # 类属性
#
# # 新增类属性
# print(Washer.height)
# Washer.width = 450
# print(Washer.width)
# #
# # 创建对象
# # 创建对象的过程也叫做 实例化对象
# # 实例化对象基本格式：对象名 类名（）
# # 实例化一个洗衣机对象
# wa = Washer()
# print(wa) # 默认显示的对象在内存中的地址
# # 第二次实例化
# wa2 = Washer()
# print(wa2)
# 内存地址不一样，说明是不同的对象，可以实例化多个对象

# 实力方法和实例属性
# 由对象调用，至少有一个self参数，执行实例方法的时候，自动将调用该方法的对象赋值给self
# class Washer:
#     height = 800 # 类属性
#     def wash(self): # self参数是类中的实例方法，必须具备的
#         print("我会洗衣服")
#         print("方法中的self：",self) # self表示当前调用该方法的对象
# wa = Washer()
# print("wa：",wa)
# # 对象调用类中方法
# wa.wash()
# wa2 = Washer()
# print("wa2",wa2)
# wa2.wash()

# self代表对象本身
#
# class Person:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#
# P1 = Person("dami",11)
# P2 = Person("cc",22)
#


class 游戏角色:
    def __init__(self,姓名,年龄): # self 创建角色中
        self.姓名=姓名
        self.年龄=年龄
    def 冲锋(self):
        print(f"{self.姓名}一个箭步冲向了敌人")
    def 洞察(self):
        print(f"{self.姓名}用敏锐的眼光环顾四周")

class 战士(游戏角色):
    def 物理攻击(self):
        print(f"{self.姓名}使用了突刺！")
    def 说话(self, 内容):
        print(f"{self.姓名}说：{内容}")

玩家1 = 战士("大米",22)
玩家1.冲锋()
玩家1.物理攻击()
玩家1.武器="宝剑"
玩家1.说话("为了联盟")





