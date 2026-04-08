from datetime import datetime
import pytest


@pytest.fixture
def f():

    print(datetime.now(), "开始执行用例")
    # 前置操作
    yield # 开始执行用例
    # 后置操作
    print(datetime.now(),"用例执行完毕")

def test_1(f):
    pass

@pytest.mark.usefixtures("f")
def test_2():
    pass