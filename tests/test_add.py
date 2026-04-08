# import pytest
# from dami import reader_csv
# def add(a,b):
#     return a+b
#
# @pytest.mark.skip
# def test_add():
#     assert add(1,2)==4
#
# class TestAdd:
#     @pytest.mark.skip
#     @pytest.mark.api
#     def test_str(self):
#         assert add("1","2")=="12"
#
#     @pytest.mark.skipif(1==1,reason="?")
#     @pytest.mark.web
#     def test_int(self):
#         assert add(1,2)==3
#
#     @pytest.mark.xfail
#     @pytest.mark.pay
#     def test_list(self):
#         assert add([1],[2,3,4])==[1,2,3,4]
#
#     @pytest.mark.xfail
#     @pytest.mark.pay
#     def test_list_(self):
#         assert add([1],[2,3,4])!=[1,2,3,4]
#
#     @pytest.mark.ddt
#     @pytest.mark.parametrize(
#         "a,b,c",
#         reader_csv("data.csv")
#     )
#     def test_ddt(self,a,b,c):
#         res = add(int(a),int(b))
#         assert res==int(c)
#
# # def test_input():
# #     a = input("请输入名字：")
# #
# # def test_output():
# #     print("hello world")
