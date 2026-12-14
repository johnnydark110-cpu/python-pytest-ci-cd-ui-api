# Python 自动化测试零基础到面试工作手册

## 使用说明

这份手册是课程，不是术语表。

每个主题都按以下顺序学习：

```text
先修知识
-> 一句话理解
-> 最小代码
-> 逐行解释
-> 运行结果
-> 常见错误
-> 自动化项目对应
-> 练习
-> 面试回答
```

不要一次读完。每学一个小节，都在电脑里输入并运行代码。先运行，再修改，再重新运行。

学习目标不是成为 Python 后端工程师，而是达到：

```text
能看懂并修改自动化框架
能独立写测试工具和脚本
能解释代码为什么这样写
能发现常见坑
能回答面试官的两到三层追问
```

---

## 学习重点地图

| 优先级 | 模块 | 学到什么程度 |
|---|---|---|
| P0 | 变量、对象、列表、字典、集合 | 会使用并解释适用场景 |
| P0 | 函数、函数对象、lambda、排序 | 能看懂并写出常见回调 |
| P0 | 异常、上下文管理器 | 能设计资源清理和异常链 |
| P0 | OOP、组合、dataclass、类型注解 | 能设计 Client、Service、Page Object |
| P0 | JSON、YAML、文件、日志 | 能写配置、报告和脱敏 |
| P0 | requests/httpx、MockTransport | 能封装 API Client 并做隔离测试 |
| P1 | 闭包、装饰器、生成器 | 能解释并写小例子 |
| P1 | 线程、进程、协程、xdist | 能区分并发模型和适用场景 |
| P1 | 单元测试、Ruff、代码质量 | 能判断测试代码是否可维护 |

> 先学 P0，再做 P1。不要从元类、描述符、CPython 源码开始。

---

# 第一章：变量、对象和数据结构

## 1.1 先理解变量不是盒子

先运行：

```python
a = [1, 2, 3]
b = a
b.append(4)

print(a)
print(b)
```

输出：

```text
[1, 2, 3, 4]
[1, 2, 3, 4]
```

为什么？

```text
a 和 b 指向同一个 list 对象
```

可以想象：

```text
a ─┐
   ├──> [1, 2, 3]
b ─┘
```

`b.append(4)` 修改的是同一个列表，所以 a 也看到了变化。

再看：

```python
a = [1, 2, 3]
b = a.copy()
b.append(4)

print(a)
print(b)
```

输出：

```text
[1, 2, 3]
[1, 2, 3, 4]
```

这里 `a.copy()` 创建了新的外层列表。

### 面试问题

#### Python 参数传递是值传递还是引用传递？

参考回答：

> 更准确地说，Python 传递的是对象引用。函数收到的是对象引用，修改可变对象会影响原对象；如果把变量重新赋值，不会改变原变量指向的对象。

---

## 1.2 list、tuple、dict、set

### list

```python
results = ["passed", "failed", "passed"]
results.append("skipped")
```

特点：

- 有序。
- 可变。
- 可以重复。

### tuple

```python
point = (10, 20)
```

特点：

- 有序。
- 不可变。
- 可以作为 dict key。

### dict

```python
case = {
    "id": "order-001",
    "status": "pending",
}
```

特点：

- 键值映射。
- key 必须可哈希。

### set

```python
statuses = {"passed", "failed", "passed"}
print(statuses)
```

输出类似：

```text
{"passed", "failed"}
```

特点：

- 自动去重。
- 无序。
- 成员判断快。

### 练习

有列表：

```python
ids = [3, 1, 2, 3, 1]
```

完成：

```python
unique_ids = list(set(ids))
sorted_ids = sorted(unique_ids)
print(sorted_ids)
```

输出：

```text
[1, 2, 3]
```

面试回答：

> set 适合去重和成员判断，但会丢失顺序；需要固定顺序时，用 set 去重后再 sorted。

---

## 1.3 可变默认参数

先运行错误代码：

```python
def add_case(case, cases=[]):
    cases.append(case)
    return cases

print(add_case("A"))
print(add_case("B"))
```

输出：

```text
["A"]
["A", "B"]
```

为什么第二次不是只有 `"B"`？

因为默认参数 `cases=[]` 只创建一次，之后的调用共享同一个列表。

正确写法：

```python
def add_case(case, cases=None):
    if cases is None:
        cases = []
    cases.append(case)
    return cases
```

运行：

```python
print(add_case("A"))
print(add_case("B"))
```

输出：

```text
["A"]
["B"]
```

结论：

```text
不要把 []、{}、set() 作为默认参数
默认值用 None，函数内再创建
```

---

## 1.4 `is` 和 `==`

```python
a = [1, 2]
b = [1, 2]

print(a == b)
print(a is b)
```

输出：

```text
True
False
```

解释：

- `==` 比较内容是否相等。
- `is` 比较是否是同一个对象。

判断空值：

```python
value = None
print(value is None)
```

正确。

不要：

```python
print(value == None)
```

虽然有时能工作，但不推荐。

---

# 第二章：函数、lambda 和排序

这一章专门解决：

```python
records.sort(key=lambda item: (item["module"], item["status"]))
```

这行代码包含四层知识：

```text
1. 函数可以作为参数
2. sort 有 key 参数
3. lambda 是匿名函数
4. tuple 可以按字段逐项比较
```

如果这四层不懂，直接看整行就是天书。下面逐层拆开。

---

## 2.1 先定义普通函数

```python
def get_number(item):
    return item[1]
```

这个函数：

- 名字叫 `get_number`。
- 接收一个参数 `item`。
- 返回 `item[1]`。

输入：

```python
print(get_number(["apple", 3]))
```

输出：

```text
3
```

---

## 2.2 函数也是对象，可以作为参数传

定义一个函数：

```python
def say_hello():
    print("hello")
```

不调用它，只把函数名赋给变量：

```python
action = say_hello
```

这里没有括号，所以没有执行函数。

调用：

```python
action()
```

输出：

```text
hello
```

关键：

```text
say_hello     是函数对象
say_hello()   是执行函数
```

---

## 2.3 写一个接收函数的函数

```python
def run_action(action):
    print("before")
    action()
    print("after")


def print_message():
    print("doing work")


run_action(print_message)
```

输出：

```text
before
doing work
after
```

发生了什么：

```text
run_action 接收 print_message 这个函数对象
run_action 内部用 action() 执行它
```

这就是回调函数。

TokenManager 的 validator 也是同理：

```python
manager = TokenManager(
    ...,
    validator=validate_token,
)
```

这里传入的是函数对象，不是函数执行结果。

---

## 2.4 先看 list.sort 不带 key

```python
numbers = [3, 1, 2]
numbers.sort()
print(numbers)
```

输出：

```text
[1, 2, 3]
```

不带 key 时，Python 直接比较每个元素本身。

如果是字符串列表：

```python
names = ["charlie", "alice", "bob"]
names.sort()
```

会按字典顺序排序。

但如果列表里是 dict：

```python
records = [
    {"module": "orders", "status": "failed"},
    {"module": "auth", "status": "passed"},
]
```

直接：

```python
records.sort()
```

会报错，因为 Python 不知道两个 dict 应该按哪个字段比较。

这时需要告诉排序规则。

---

## 2.5 `key` 参数是什么

`sort(key=...)` 的含义是：

```text
对每个元素调用 key 函数
用返回结果决定排序
```

例如：

```python
records = [
    {"module": "orders", "status": "failed"},
    {"module": "auth", "status": "passed"},
]


def get_module(item):
    return item["module"]


records.sort(key=get_module)
print(records)
```

输出：

```text
[
    {"module": "auth", "status": "passed"},
    {"module": "orders", "status": "failed"}
]
```

执行过程：

```text
第一条记录 -> get_module 返回 "orders"
第二条记录 -> get_module 返回 "auth"
按 "auth" 和 "orders" 排序
```

注意：

```text
sort 不会用 get_module 的返回值替换原记录
返回值只用于比较
```

---

## 2.6 什么是 lambda

普通函数：

```python
def get_module(item):
    return item["module"]
```

如果这个函数只在这里用一次，而且只有一行，可以写成 lambda：

```python
get_module = lambda item: item["module"]
```

左右对应：

```text
def get_module(item):   -> lambda item:
    return item["module"]  -> item["module"]
```

lambda 语法：

```python
lambda 参数: 表达式
```

它不是“高级魔法”，只是一个没有名字的小函数。

注意：

```text
lambda 只能包含表达式
不能写多条语句
不能写 return
表达式的结果就是返回值
```

调用：

```python
print(get_module({"module": "orders"}))
```

输出：

```text
orders
```

---

## 2.7 把 lambda 放进 sort

先写普通函数：

```python
def get_module(item):
    return item["module"]


records.sort(key=get_module)
```

改成 lambda：

```python
records.sort(key=lambda item: item["module"])
```

完全等价。

逐段读：

```text
records.sort       对 records 原地排序
key=               指定排序依据函数
lambda item:       接收每个元素的匿名函数
item["module"]     返回排序依据
```

---

## 2.8 为什么多字段排序要用 tuple

现在有数据：

```python
records = [
    {"module": "orders", "status": "passed"},
    {"module": "auth", "status": "failed"},
    {"module": "orders", "status": "failed"},
    {"module": "auth", "status": "passed"},
]
```

需求：

```text
先按 module 升序
module 相同，再按 status 升序
```

让 key 函数返回一个 tuple：

```python
def get_sort_keys(item):
    return item["module"], item["status"]
```

等价 lambda：

```python
records.sort(key=lambda item: (item["module"], item["status"]))
```

每个元素得到的排序键：

```text
{"module": "orders", "status": "passed"}
-> ("orders", "passed")

{"module": "auth", "status": "failed"}
-> ("auth", "failed")
```

Python 比较 tuple 时从左到右：

```text
先比较第一个字段 module
如果第一个字段相等，再比较第二个字段 status
```

排序结果可能是：

```text
auth, failed
auth, passed
orders, failed
orders, passed
```

这就是“多字段排序”的原理。

---

## 2.9 为什么用括号

```python
lambda item: (item["module"], item["status"])
```

冒号右侧是一个 tuple。

没有括号也可以：

```python
lambda item: item["module"], item["status"]
```

但加括号更清楚。

不要误写成：

```python
lambda item: [item["module"], item["status"]]
```

这里返回的是 list，虽然也可能参与比较，但语义上是“列表”，不如 tuple 清晰。

---

## 2.10 如果一个字段要降序

最简单的写法是追加负号，但只适用于数字：

```python
records.sort(key=lambda item: (item["score"] * -1, item["name"]))
```

对字符串不能写 `item["name"] * -1`。

如果混合升降序，可以使用稳定排序：

```python
records.sort(key=lambda item: item["name"])
records.sort(key=lambda item: item["score"], reverse=True)
```

Python 的排序是稳定的，所以先按次要字段排，再按主要字段排。

也可以按优先级字典：

```python
status_order = {
    "failed": 0,
    "flaky": 1,
    "passed": 2,
}

records.sort(
    key=lambda item: (
        item["module"],
        status_order[item["status"]],
    )
)
```

这适合“failed 排前面，passed 排后面”的业务优先级，而不是字母顺序。

---

## 2.11 sort 和 sorted 的区别

### `list.sort()`

```python
records.sort(key=lambda item: item["module"])
```

- 原地排序。
- 修改原列表。
- 返回 None。

### `sorted()`

```python
new_records = sorted(records, key=lambda item: item["module"])
```

- 返回新列表。
- 不改原列表。

面试回答：

> 需要保持原顺序时用 sorted，允许原地修改且关注性能时用 sort。sort 返回 None，不要写成 `records = records.sort()`。

---

## 2.12 常见错误

### 错误一：忘记写参数

```python
records.sort(key=lambda: item["module"])
```

错误：lambda 没有接收 item。

正确：

```python
records.sort(key=lambda item: item["module"])
```

### 错误二：返回了函数，不是字段值

```python
records.sort(key=lambda item: item.get)
```

错误：返回的是字典方法，而不是字段值。

正确：

```python
records.sort(key=lambda item: item.get("module"))
```

### 错误三：直接对比不同类型

```python
records.sort(key=lambda item: item["score"])
```

如果有的 score 是数字、有的是字符串，会报错。

先清洗类型：

```python
records.sort(key=lambda item: int(item["score"]))
```

### 错误四：把 sort 结果当新列表

错误：

```python
new_records = records.sort(...)
```

`new_records` 是 None。

正确：

```python
new_records = sorted(records, ...)
```

---

## 2.13 自动化项目中的应用

测试失败汇总可能长这样：

```python
tests = [
    {"module": "orders", "status": "failed"},
    {"module": "auth", "status": "passed"},
    {"module": "orders", "status": "passed"},
]
```

需要报表展示：

```text
先按模块
同模块内 failed 排前面
```

代码：

```python
status_priority = {
    "failed": 0,
    "flaky": 1,
    "passed": 2,
}

tests.sort(
    key=lambda item: (
        item["module"],
        status_priority[item["status"]],
    )
)
```

这就是为什么 key 函数和 lambda 不是面试装饰，而是测试报告、失败列表、日志统计中的常用能力。

---

## 2.14 本章练习

### 练习一

数据：

```python
tests = [
    {"module": "orders", "status": "passed", "duration": 12},
    {"module": "auth", "status": "failed", "duration": 8},
    {"module": "orders", "status": "failed", "duration": 20},
    {"module": "auth", "status": "passed", "duration": 5},
]
```

要求：

```text
1. 按 module 升序
2. module 相同，failed 排前面
3. module 也相同，duration 长的排前面
```

参考答案：

```python
status_priority = {"failed": 0, "passed": 1}

tests.sort(
    key=lambda item: (
        item["module"],
        status_priority[item["status"]],
        -item["duration"],
    )
)
```

### 练习二

把上面的 lambda 改写成普通函数：

```python
def test_sort_key(item):
    return (
        item["module"],
        status_priority[item["status"]],
        -item["duration"],
    )

tests.sort(key=test_sort_key)
```

验收：

- 能说出 `key=` 接收的是函数对象。
- 能说出函数会在每个元素上执行一次。
- 能解释返回 tuple 的比较规则。
- 能解释 `sort` 和 `sorted` 区别。

---

# 第三章：循环、推导式和统计

## 3.1 普通循环

```python
tests = [
    {"module": "orders", "status": "passed"},
    {"module": "auth", "status": "failed"},
]

for test in tests:
    print(test["module"], test["status"])
```

含义：

```text
依次取出 tests 中的每个 dict
赋给 test
执行缩进的循环体
```

## 3.2 列表推导式

需求：取出所有失败的 module。

普通写法：

```python
failed_modules = []
for test in tests:
    if test["status"] == "failed":
        failed_modules.append(test["module"])
```

列表推导式：

```python
failed_modules = [
    test["module"]
    for test in tests
    if test["status"] == "failed"
]
```

读法：

```text
对 tests 中每个 test
如果 status 是 failed
就产出 test["module"]
```

## 3.3 字典统计

```python
counts = {}

for test in tests:
    status = test["status"]
    counts[status] = counts.get(status, 0) + 1

print(counts)
```

`counts.get(status, 0)`：

> 如果 key 存在返回当前值，否则返回 0。

## 3.4 `defaultdict` 和 `Counter`

```python
from collections import Counter

counts = Counter(item["status"] for item in tests)
print(counts)
```

适合：

- 快速计数。
- 统计日志状态。
- 失败类型汇总。

---

# 第四章：函数、闭包和装饰器

## 4.1 函数参数

```python
def create_order(title, amount=10, *, status="pending"):
    return title, amount, status
```

- `title` 普通参数。
- `amount` 有默认值。
- `status` 是 keyword-only，必须以 `status=...` 传入。

## 4.2 闭包

```python
def make_validator(expected_token):
    def validate(token):
        return token == expected_token
    return validate

validator = make_validator("abc")
print(validator("abc"))
print(validator("wrong"))
```

输出：

```text
True
False
```

这里 `validate` 记住了 `expected_token`。

项目中的应用：

```python
def validate_token(token):
    orders = OrderService(api_client, token)
    return orders.list_orders().status_code == 200

manager = TokenManager(
    ...,
    validator=validate_token,
)
```

`validate_token` 捕获了 `api_client`。

## 4.3 装饰器

装饰器是接收函数并返回新函数的函数。

```python
from functools import wraps

def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("start", func.__name__)
        result = func(*args, **kwargs)
        print("end", func.__name__)
        return result
    return wrapper
```

使用：

```python
@log_call
def add(a, b):
    return a + b
```

等价于：

```python
add = log_call(add)
```

为什么使用：

- 在函数前后添加日志。
- 记录耗时。
- 重试。
- Allure step。

为什么不重试所有异常：

- AssertionError 是测试判断失败。
- 业务错误代表产品行为。
- 只有瞬时环境或传输错误才适合重试。

---

# 第五章：异常和上下文管理器

## 5.1 异常语法

```python
try:
    value = int("abc")
except ValueError:
    print("invalid number")
else:
    print("success", value)
finally:
    print("always runs")
```

输出：

```text
invalid number
always runs
```

## 5.2 自定义异常

```python
class AutomationError(Exception):
    pass

class APIClientError(AutomationError):
    pass

class APITransportError(APIClientError):
    pass
```

为什么：

- 方便上层统一处理。
- 保留 method、url、cause 等信息。
- 便于区分传输错误和业务错误。

## 5.3 异常链

```python
try:
    raise TimeoutError("connection timeout")
except TimeoutError as exc:
    raise APITransportError("无法获得响应") from exc
```

为什么：

> 上层看到统一异常，同时保留底层 cause 和原始堆栈。

## 5.4 上下文管理器

```python
class Resource:
    def __enter__(self):
        print("open")
        return self

    def __exit__(self, exc_type, exc, tb):
        print("close")
```

使用：

```python
with Resource():
    print("use")
```

输出：

```text
open
use
close
```

即使 with 内发生异常，`__exit__` 仍然执行。

---

# 第六章：OOP、组合和类型

## 6.1 最小类

```python
class APIClient:
    def __init__(self, base_url):
        self.base_url = base_url

    def get(self, path):
        return f"GET {self.base_url}{path}"
```

解释：

- `__init__` 初始化实例。
- `self` 指向当前对象。
- `self.base_url` 是实例状态。

## 6.2 组合

```python
class OrderService:
    def __init__(self, client, token):
        self.client = client
        self.token = token

    def list_orders(self):
        return self.client.get("/orders", token=self.token)
```

为什么用组合：

- OrderService 使用 APIClient。
- APIClient 可以替换成 Mock。
- 不需要把 HTTP 细节放进 Service。

## 6.3 dataclass

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class OrderData:
    title: str
    amount: float
```

适合测试内部数据。

## 6.4 Pydantic

适合：

- 配置。
- API 请求入参。
- 响应校验。
- 类型转换。

## 6.5 Protocol

```python
from typing import Protocol

class AuthLike(Protocol):
    def get_token(self, username: str, password: str) -> str:
        ...
```

用于描述行为接口，测试替身只要实现方法即可。

---

# 第七章：生成器、文件和日志

## 7.1 生成器

```python
def numbers():
    yield 1
    yield 2
    yield 3

for number in numbers():
    print(number)
```

输出：

```text
1
2
3
```

`yield` 不会一次性生成全部数据。

## 7.2 逐行读取日志

```python
def read_lines(path):
    with open(path, encoding="utf-8") as file:
        for line in file:
            yield line.strip()
```

适合大文件。

## 7.3 JSON 和 YAML

```python
import json
import yaml

data = json.loads('{"status": "passed"}')

with open("config.yaml", encoding="utf-8") as file:
    config = yaml.safe_load(file)
```

## 7.4 日志脱敏

```python
SENSITIVE_KEYS = {
    "token",
    "password",
    "authorization",
    "cookie",
}

def redact(value):
    if isinstance(value, dict):
        result = {}
        for key, item in value.items():
            if key.lower() in SENSITIVE_KEYS:
                result[key] = "***REDACTED***"
            else:
                result[key] = redact(item)
        return result
    if isinstance(value, list):
        return [redact(item) for item in value]
    return value
```

---

# 第八章：线程、进程、协程和 HTTP

## 8.1 线程池

```python
from concurrent.futures import ThreadPoolExecutor

def task(number):
    return number * 2

with ThreadPoolExecutor(max_workers=3) as pool:
    results = list(pool.map(task, [1, 2, 3, 4]))

print(results)
```

适合 I/O。

## 8.2 协程

```python
import asyncio

async def task(number):
    await asyncio.sleep(0.1)
    return number * 2

async def main():
    results = await asyncio.gather(
        task(1),
        task(2),
        task(3),
    )
    print(results)

asyncio.run(main())
```

适合异步网络请求。

## 8.3 xdist 和异步的区别

```text
asyncio：一个进程里并发等待多个 I/O
xdist：多个进程执行多个测试
```

## 8.4 httpx Client

```python
import httpx

with httpx.Client(
    base_url="http://localhost:8000",
    timeout=10,
) as client:
    response = client.get("/openapi.json")
    print(response.status_code)
```

## 8.5 httpx MockTransport

```python
def handler(request):
    return httpx.Response(
        200,
        json={"ok": True},
        request=request,
    )

transport = httpx.MockTransport(handler)

with httpx.Client(
    base_url="http://fake.test",
    transport=transport,
) as client:
    response = client.get("/health")
    print(response.json())
```

handler 会被调用，因为 Client 使用传入的 transport 的 `handle_request`。

---

# 第九章：测试代码质量

## 9.1 好测试的标准

```text
只验证一个清晰行为
断言业务结果
数据唯一并可清理
不依赖执行顺序
失败原因明确
不把实现细节写死
```

## 9.2 坏测试的样子

```python
def test_order():
    response = httpx.post("http://localhost/orders")
    assert response
```

问题：

- 裸 HTTP。
- 没有鉴权。
- 没有断言业务状态。
- 没有清理。
- 没有环境配置。

## 9.3 好测试的样子

```python
def test_order_can_be_created(order_service, order_data):
    response = order_service.create_order(
        title=order_data.title,
        amount=order_data.amount,
        status=order_data.status,
    )

    assert response.status_code == 201
    body = response.json()
    assert body["title"] == order_data.title
    assert body["amount"] == order_data.amount
```

## 9.4 代码质量检查

- 类型注解。
- Ruff。
- 单元测试。
- 不吞异常。
- 日志脱敏。
- 依赖锁定。
- 不提交 secret。

---

# 第十章：每日练习模板

每天学习一个主题时，按下面记录：

```text
主题：
我的一句话理解：
最小可运行代码：
运行结果：
常见错误：
项目对应文件：
面试官可能追问：
我的回答：
还不能解释的地方：
```

不要只写“学会了”。如果不看资料能写出代码、跑出结果并解释原因，才算学会。

---

# 结语

学习 Python 的正确顺序不是“背所有语法”，而是：

```text
先能读懂对象和函数
-> 会写小例子
-> 能看框架代码
-> 能独立修改
-> 能解释取舍
```

特别记住这条学习规则：

> 遇到一行看不懂的代码，不要整行硬背。把它拆成语法、函数、参数、数据结构和运行时结果，一层一层验证。

例如：

```python
records.sort(key=lambda item: (item["module"], item["status"]))
```

拆开后是：

```text
函数对象
-> sort 的 key 参数
-> lambda 匿名函数
-> 返回 tuple
-> tuple 按字段比较
-> 原地排序
```

每层都能举例解释，才是真正掌握。
