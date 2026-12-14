# 西门子自动化测试面试深度教材

## 0. 这本教材怎么用

这不是知识点目录，而是可以逐章练习的面试教材。

每个章节按以下结构组织：

```text
概念
-> 原理
-> 代码
-> 当前项目中的对应位置
-> 常见追问
-> 练习
-> 验收标准
```

学习原则：

1. 先理解问题，不要背术语。
2. 每个概念至少写一个 20 到 50 行的小例子。
3. 能在当前项目中找到对应代码。
4. 不看资料，用 2 分钟讲给一个不懂自动化的人听。
5. 每次学完，主动问自己两个追问：

```text
为什么这样做？
如果条件变化，会出什么问题？
```

学习通过的标准不是“看过”，而是：

```text
能写
能跑
能解释
能改
能回答追问
```

> 说明：本手册中的代码分为“完整小例子”和“结合项目上下文的概念片段”。概念片段用于解释设计，不保证单独复制即可运行；真正的逐层运行练习以 Python 零基础工作手册为主。

---

# 第一部分：面试回答的总框架

## 1. 技术问题怎么回答

回答技术问题不要只背定义，使用下面的结构：

```text
定义：它是什么
使用：项目里怎么用
原因：为什么用它
取舍：有什么限制
排错：出问题怎么看
```

示例：为什么使用上下文管理器？

> 上下文管理器保证资源在正常或异常退出时都能释放。项目里的 HTTP Client 和浏览器都通过 `with` 管理连接或进程。普通函数需要调用方记得关闭，容易泄露；上下文管理器把关闭逻辑集中起来。它的限制是资源生命周期必须明确，不适合跨越很长、不可控的业务流程。

## 2. 项目问题怎么回答

```text
痛点：原来的问题
目标：要解决什么
动作：我做了什么
结果：带来什么变化
取舍：为什么没有选择另一条路
```

## 3. 不会的问题怎么回答

不要猜底层实现。用下面的四句：

```text
我没有把这一层作为主要工作。
我实际负责的是另一层。
如果项目需要，我会这样和对应研发协作。
我可以在入职后补齐这部分知识。
```

---

# 第二部分：软件测试理论与测试设计

## 1. 测试的本质

测试不是“证明代码没有 bug”，而是：

> 在已知约束下，用可复现的证据判断产品是否满足预期，并识别仍未消除的风险。

测试活动包括：

```text
需求分析
风险识别
测试策略
测试设计
数据准备
执行
缺陷管理
回归
质量评估
```

## 2. 测试层级

### 单元测试

测试函数、类、工具类或一个小模块。

特点：

- 执行快。
- 依赖少。
- 失败定位清晰。
- 适合框架自身逻辑。

例子：

- 脱敏函数是否正确处理嵌套字典。
- token 缓存是否只登录一次。
- YAML 加载器是否拒绝重复 ID。

项目对应：

- 单元测试验证 `APIClient`、`TokenManager`、`SchemaValidator`。

### 集成测试

验证两个或多个组件一起工作。

例如：

- API + SQLite。
- API + 鉴权。
- API + 文件存储。
- 浏览器 + 前端 + 后端。

项目对应：

- API 测试通过真实服务验证鉴权和订单。
- UI 测试验证页面和接口联动。

### 系统测试

从用户或业务流程角度验证整个系统。

例如：

- 登录 → 创建订单 → 搜索 → 修改 → 删除。
- 多端登录 → 一端操作 → 另一端同步。
- 公告配置 → 调度 → 客户端接收。

### 验收测试

验证系统是否满足业务验收标准，通常由产品、业务或客户参与。

## 3. 测试类型

| 类型 | 目标 |
|---|---|
| 功能测试 | 功能是否符合需求 |
| 集成测试 | 组件间接口和数据是否正确 |
| 回归测试 | 变更是否破坏已有功能 |
| 冒烟测试 | 核心流程是否可用 |
| 兼容性测试 | 不同平台、浏览器、设备 |
| 性能测试 | 延迟、吞吐和资源 |
| 稳定性测试 | 长时间运行和故障恢复 |
| 安全测试 | 鉴权、越权、敏感信息 |
| 可用性/体验测试 | 用户是否容易完成任务 |

## 4. 风险优先测试

测试资源有限，需要按风险排序：

```text
风险 = 发生概率 × 用户影响 × 发现难度
```

高风险场景：

- 核心收益路径。
- 鉴权和权限。
- 数据写入和删除。
- 跨端同步。
- 支付、通知、会议等不可逆操作。
- 复杂依赖和弱网。

低风险场景：

- 纯展示、低影响、容易手工确认的内容。

面试回答：

> 我不会平均分配测试时间，而是先看失败概率和用户影响。高风险和变更集中的路径优先手工与自动化双重覆盖，低风险场景更多依赖探索性测试或抽样。

## 5. 测试计划

测试计划至少包含：

```text
目标
范围
不测试范围
测试策略
测试类型
环境和数据
人员分工
进度和里程碑
风险和依赖
准入条件
准出条件
回归策略
```

## 6. 测试准入和准出

准入：

- 需求明确。
- 环境可用。
- 构建可部署。
- 核心依赖可用。
- 测试数据准备完成。

准出：

- P0/P1 场景通过。
- 关键缺陷关闭或有明确风险接受。
- 回归范围完成。
- 自动化 smoke 通过。
- 性能和稳定性无明显退化。
- 已知风险、回滚和监控明确。

## 7. 测试用例设计

一条好测试用例要满足：

- 目的明确。
- 前置条件清楚。
- 步骤最小化。
- 预期结果可验证。
- 数据可准备和清理。
- 失败可定位。

### 等价类

把输入分成能产生相同行为的集合。

例如金额：

```text
负数：非法
0：非法
0.01：边界合法
普通正数：合法
超大金额：边界风险
```

### 边界值

重点测试：

```text
最小合法值
最大合法值
刚好低于最小值
刚好高于最大值
```

### 状态转换

订单状态：

```text
pending -> paid -> shipped -> done
```

测试：

- 合法状态转换。
- 非法跳转。
- 重复操作。
- 取消和回退。

## 8. 测试设计常见追问

### 为什么不能只做正向测试？

> 用户和外部依赖都会触发异常路径。负向测试能验证错误码、错误提示、数据状态和系统恢复能力，正向测试无法覆盖这些风险。

### 测试覆盖率高是否代表质量高？

> 不代表。覆盖率只能说明代码被执行过，不能说明断言有效、业务场景完整或用户风险已覆盖。风险覆盖、断言质量、数据隔离和失败可诊断性更重要。

### 如何处理无法复现的问题？

> 记录版本、环境、账号、网络、时间和步骤；保留日志、请求响应和截图；从数据、时序、环境和产品变更四个方向缩小；不先靠重复运行掩盖问题。

---

# 第三部分：Python 基础

## 1. 数据结构

### list

适合：

- 有序结果。
- 测试步骤。
- 请求列表。

操作复杂度：

- 尾部 append 通常 O(1)。
- 中间 insert/remove O(n)。
- 按索引访问 O(1)。

### tuple

适合：

- 固定结构。
- 不允许修改的数据。

### dict

适合：

- JSON。
- 配置。
- 映射关系。

平均查找 O(1)，但 key 必须可哈希。

### set

适合：

- 去重。
- 成员判断。

### 常见追问

#### 为什么 list 不能作为 dict 的 key？

> list 可变，哈希值可能变化；dict 需要稳定哈希定位 key。

#### 如何把两个列表变成字典？

```python
keys = ["a", "b"]
values = [1, 2]
mapping = dict(zip(keys, values))
```

#### 如何按多个字段排序？

不要直接背整行。先拆成四层：

```text
1. 函数可以作为参数传给另一个函数
2. sort(key=...) 用 key 函数的返回值排序
3. lambda item: (...) 是只有一行的匿名函数
4. tuple 从左到右比较
```

普通函数写法：

```python
def sort_key(item):
    return item["module"], item["status"]

records.sort(key=sort_key)
```

等价 lambda 写法：

```python
records.sort(key=lambda item: (item["module"], item["status"]))
```

以两条记录为例：

```python
records = [
    {"module": "orders", "status": "passed"},
    {"module": "auth", "status": "failed"},
    {"module": "orders", "status": "failed"},
]
```

排序时，每条记录先被转换成：

```text
("orders", "passed")
("auth", "failed")
("orders", "failed")
```

Python 先比较第一个元素 `module`；第一个相等时，再比较第二个元素 `status`。

因此结果按 `module` 升序，同模块内按 `status` 升序。

详细逐层教学见同目录下的 Python 零基础工作手册。

## 2. 可变对象和默认参数

错误：

```python
def append_case(case, cases=[]):
    cases.append(case)
    return cases
```

正确：

```python
def append_case(case, cases=None):
    cases = [] if cases is None else cases
    cases.append(case)
    return cases
```

原因：

> 默认值只在函数定义时创建一次，多个调用共享同一个 list。

## 3. 浅拷贝和深拷贝

```python
import copy

original = {"headers": {"Authorization": "token"}}
shallow = copy.copy(original)
deep = copy.deepcopy(original)
```

浅拷贝：

- 外层字典变化不共享。
- 嵌套 headers 仍共享。

深拷贝：

- 嵌套结构也复制。

测试请求 body 和配置时，错误共享会导致一个测试修改另一个测试的数据。

## 4. 函数、闭包和装饰器

### 函数是一等对象

函数可以：

- 赋给变量。
- 作为参数。
- 作为返回值。
- 放进列表和字典。

```python
def validate(token):
    return token == "valid"

validator = validate
print(validator("valid"))
```

### 闭包

```python
def make_validator(expected):
    def validator(token):
        return token == expected
    return validator
```

闭包捕获的是变量，不是简单的文本复制。

### 装饰器

```python
from functools import wraps

def retry(times, exceptions):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_error = None
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as exc:
                    last_error = exc
                    if attempt == times:
                        raise
            raise last_error
        return wrapper
    return decorator
```

面试追问：

- 为什么要 `@wraps`？
- 为什么只捕获指定异常？
- 如果函数返回协程，装饰器要怎么处理？
- 重试和 Allure step 能否组合？

## 5. 异常

### 自定义异常

```python
class AutomationError(Exception):
    pass

class APIClientError(AutomationError):
    pass

class TransportError(APIClientError):
    def __init__(self, method, url, cause):
        super().__init__(f"{method} {url} failed: {cause}")
        self.method = method
        self.url = url
        self.cause = cause
```

### 异常链

```python
try:
    call_api()
except TimeoutError as exc:
    raise TransportError("GET", "/orders", exc) from exc
```

为什么：

> 上层可以捕获统一框架异常，同时保留底层 cause 和堆栈，便于定位。

### 重试边界

可以重试：

- 连接拒绝。
- 短暂超时。
- DNS 瞬时错误。
- 明确的 503。

不要重试：

- AssertionError。
- 400。
- 401/403。
- 产品业务错误。

## 6. 上下文管理器

### 类实现

```python
class Resource:
    def __enter__(self):
        self.opened = True
        return self

    def __exit__(self, exc_type, exc, tb):
        self.opened = False
```

### 装饰器实现

```python
from contextlib import contextmanager

@contextmanager
def temporary_value():
    value = create()
    try:
        yield value
    finally:
        value.close()
```

追问：

- 如果 `__enter__` 抛异常，`__exit__` 会执行吗？
- 为什么 `finally` 适合清理？
- `__exit__` 返回 True 会怎样？

## 7. OOP 和组合

### 继承

适合稳定的 is-a 关系：

```python
class BasePage:
    ...

class LoginPage(BasePage):
    ...
```

### 组合

适合 has-a/uses-a：

```python
class OrderService:
    def __init__(self, api_client, token):
        self.api_client = api_client
        self.token = token
```

测试框架优先组合，因为：

- 依赖清晰。
- 容易注入 Mock/Stub。
- 避免继承层次过深。
- 更便于替换实现。

### dataclass

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class OrderData:
    title: str
    amount: float
```

适合内部测试数据，不负责复杂外部输入校验。

### Pydantic

适合：

- 配置。
- 请求/响应。
- 类型转换。
- 未知字段控制。

### Protocol

```python
from typing import Protocol

class AuthLike(Protocol):
    def get_token(self, username: str, password: str) -> str:
        ...
```

只要对象实现 `get_token`，就可以作为 AuthLike 使用。

## 8. 类型注解

```python
from collections.abc import Callable

Validator = Callable[[str], bool]

def register_validator(validator: Validator) -> None:
    ...
```

注意：

- 注解默认不做运行时检查。
- Pydantic 负责运行时校验。
- `cast` 不改变对象，只影响类型检查器。
- 不要为了消除报错到处使用 `Any`。

## 9. 迭代器和生成器

### iterable

能被 for 遍历的对象，例如 list、dict。

### iterator

有 `__next__` 的对象，会保存遍历状态。

```python
numbers = [1, 2, 3]
iterator = iter(numbers)
print(next(iterator))
```

### generator

```python
def read_records(path):
    with open(path, encoding="utf-8") as file:
        for line in file:
            yield line.strip()
```

为什么适合日志：

- 不一次性读入内存。
- 可以逐步处理。
- 适合流式统计和转换。

## 10. 文件、JSON、YAML

### JSON

```python
import json

data = json.loads('{"status": "passed"}')
text = json.dumps(data, ensure_ascii=False, indent=2)
```

### YAML

```python
import yaml

with open("config.yaml", encoding="utf-8") as file:
    data = yaml.safe_load(file)
```

`safe_load` 不加载任意 Python 对象，降低安全风险。

### pathlib

```python
from pathlib import Path

path = Path("testdata") / "orders.yaml"
text = path.read_text(encoding="utf-8")
```

## 11. 日志

### 最小结构

```python
import logging

logger = logging.getLogger("automation")
logger.info("request finished")
```

### 脱敏

```python
SENSITIVE = {"token", "password", "authorization", "cookie"}

def redact(value):
    if isinstance(value, dict):
        return {
            key: "***REDACTED***"
            if key.lower() in SENSITIVE
            else redact(item)
            for key, item in value.items()
        }
    if isinstance(value, list):
        return [redact(item) for item in value]
    return value
```

追问：

- 为什么日志不应该用 print？
- 日志级别怎么选？
- 为什么日志里的 token 也要脱敏？
- 日志和异常有什么区别？

---

# 第四部分：并发和 HTTP

## 1. 线程

适合 I/O：

- 请求。
- 文件。
- 数据库等待。

```python
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=5) as pool:
    results = list(pool.map(call_api, urls))
```

问题：

- 共享状态需要锁。
- Python GIL 限制 CPU 并行。

## 2. 进程

适合：

- CPU 密集。
- 进程隔离。
- pytest-xdist worker。

进程间不共享内存，测试数据和资源必须独立。

## 3. 协程

```python
import asyncio
import httpx

async def call(client, url):
    response = await client.get(url)
    return response.status_code

async def main():
    async with httpx.AsyncClient() as client:
        results = await asyncio.gather(
            call(client, "/a"),
            call(client, "/b"),
        )
```

## 4. 三者对比

| 方式 | 单位 | 适合 |
|---|---|---|
| 线程 | 线程 | I/O，共享内存 |
| 进程 | 进程 | CPU、隔离 |
| 协程 | task/协程 | 高并发异步 I/O |
| xdist | 测试项 | 多进程测试运行 |

## 5. requests 和 httpx

### requests

- 简单。
- 生态成熟。
- 适合已有同步测试。

### httpx

- 同步/异步。
- timeout、连接池。
- MockTransport。
- 方便做网络层单元测试。

### 连接池

```python
with httpx.Client(timeout=10) as client:
    for path in paths:
        client.get(path)
```

不要在每条请求中新建 Client，否则连接池复用失效。

### timeout

必须设置：

```python
httpx.Timeout(connect=2, read=10, write=5, pool=2)
```

### 4xx/5xx

> 默认保留 Response，让测试根据业务断言；传输层错误单独抛出。

### MockTransport

```python
def handler(request):
    assert request.method == "GET"
    return httpx.Response(200, json={"ok": True}, request=request)

transport = httpx.MockTransport(handler)
client = httpx.Client(
    base_url="http://fake.test",
    transport=transport,
)
```

为什么 handler 会被调用：

> HTTPX Client 在发送时调用 `_transport.handle_request(request)`；MockTransport 的 handle_request 再调用 handler。

---

# 第五部分：pytest 和自动化框架

## 1. pytest 发现

```text
test_*.py
Test*
test_*
testpaths = tests
```

收集阶段会导入测试模块并求值参数化数据。

## 2. fixture

```python
@pytest.fixture(scope="session")
def api_client(settings):
    with Client(settings.base_url) as client:
        yield client
```

fixture 的作用：

- 资源创建。
- 依赖注入。
- setup/teardown。
- 共享和隔离。

## 3. scope

```text
session：一个 worker 内共享
module：模块内共享
class：类内共享
function：每条测试独立
```

xdist 下每个 worker 有独立的 session fixture，不是全局共享。

## 4. conftest

conftest.py 可以放：

- 共享 fixture。
- 命令行参数。
- hook。
- collection 过滤。

风险：

- 影响范围大。
- 修改后需要完整回归。
- 不要把所有业务都塞进 conftest。

## 5. hook

### 常用 hook

- `pytest_addoption`：增加参数。
- `pytest_configure`：配置阶段。
- `pytest_collection_modifyitems`：过滤/排序测试。
- `pytest_runtest_makereport`：生成报告时。
- `pytest_runtest_logreport`：记录结果。
- `pytest_sessionfinish`：会话结束。

### 失败 hook

```python
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.failed:
        attach_failure_context(item, report)
```

为什么用 hook：

> 失败取证、截图、日志和报告是横切能力，不应该重复写在每条测试里。

## 6. 参数化

```python
@pytest.mark.parametrize(
    ("amount", "expected"),
    [(10, 201), (0, 422)],
    ids=["positive", "zero"],
)
def test_create_order(amount, expected, service):
    response = service.create_order(...)
    assert response.status_code == expected
```

场景参数化负责描述输入和预期；工厂负责生成运行时唯一数据。

## 7. marker

```python
pytestmark = [
    pytest.mark.regression,
    pytest.mark.serial,
]
```

marker 必须先注册；开启 strict markers，避免拼写错误导致筛选失效。

## 8. 框架分层

```text
Test
  -> Service / Page Object
  -> Client / Browser / DB / Data
  -> Config / Logger / Trace / Report
```

测试层只写业务行为和断言。

### 框架设计追问

#### 为什么要 Service 层？

> 把接口路径、payload、鉴权和业务动作集中起来，接口变化只改一处，测试不依赖底层 HTTP。

#### 为什么要 Page Object？

> 把定位器、等待和交互集中起来，页面变化不扩散到所有测试。

#### 为什么不要直接操作数据库？

> 数据库是持久化事实的验证手段之一，不能替代业务 API。直接写库会绕过真实业务规则，清理和测试数据应由受控客户端和 fixture 管理。

## 9. 框架自身测试

应测试：

- 配置类型和优先级。
- token 缓存和刷新。
- API 异常转换。
- MockTransport。
- Schema 校验。
- YAML 加载。
- 脱敏函数。
- flaky 汇总。

不依赖真实服务，使用 Mock、Stub 和临时文件。

---

# 第六部分：API 自动化

## 1. 请求组成

```text
method
url
query params
headers
cookies
body
timeout
```

响应：

```text
status code
headers
body
request
elapsed
```

## 2. 鉴权

```text
登录/注册
-> token
-> Authorization: Bearer token
-> 访问资源
-> 过期或失效
-> 刷新 token
```

token 缓存：

```text
第一次获取 -> 登录
缓存仍有效 -> 复用
缓存失效 -> 重新登录
```

## 3. 业务错误和传输错误

| 类型 | 例子 | 测试处理 |
|---|---|---|
| 业务错误 | 401、404、409、422 | 断言状态码和响应体 |
| 传输错误 | DNS、连接拒绝、超时 | 框架异常，有限重试 |
| 断言错误 | 响应字段不符 | 测试失败，不重试 |

## 4. 测试用例设计

创建订单接口：

```text
成功创建
最小正金额
零金额
负金额
空标题
标题过长
非法状态
未登录
无权限
其他用户访问
重复提交/幂等
```

## 5. 契约测试

JSON Schema 可以检查：

- 必填字段。
- 类型。
- 枚举。
- 数值范围。
- 额外字段。

不能检查：

- 订单是否属于当前用户。
- 搜索结果是否正确。
- 数据库是否真的写入。

## 6. Mock 和 Stub

### Stub

提供可控返回：

```python
class StubAuth:
    def get_token(self):
        return "stub-token"
```

### Mock

记录调用：

```python
auth = Mock()
manager = TokenManager(auth, ...)
manager.get_valid_token()
assert auth.get_token.call_count == 1
```

### MockTransport

替换网络层：

```python
transport = httpx.MockTransport(handler)
client = httpx.Client(transport=transport)
```

## 7. 测试数据

```text
生成唯一用户
生成唯一订单
fixture 创建
测试使用
teardown 删除
查询确认不存在
```

不要依赖：

- 固定共享账号。
- 上一个测试留下的数据。
- 手工准备好的数据库行。
- 生产真实用户。

---

# 第七部分：UI 和多端自动化

## 1. UI 自动化的定位

UI 自动化验证：

- 用户可见行为。
- 页面和接口联动。
- 跨端状态。
- 关键业务流程。

不适合：

- 所有参数组合。
- 所有边界值。
- 只靠像素或 DOM 层级。

## 2. Page Object

```python
class LoginPage(BasePage):
    USERNAME = "username"
    PASSWORD = "password"
    SUBMIT = "submit"

    def login(self, username, password):
        self.fill(self.USERNAME, username)
        self.fill(self.PASSWORD, password)
        self.click(self.SUBMIT)
```

测试：

```python
def test_login(page):
    login = LoginPage(page)
    login.open()
    login.login("user", "password")
    login.expect_logged_in()
```

## 3. 显式等待

不推荐：

```python
time.sleep(5)
```

推荐：

```python
expect(locator).to_be_visible(timeout=5000)
```

等待的是业务状态，而不是固定时间。

## 4. UI 失败排查

```text
截图
-> URL
-> locator
-> 等待条件
-> 网络请求
-> 浏览器日志
-> 权限和数据
-> 产品变更
```

## 5. 多端差异

| 平台 | 主要差异 |
|---|---|
| Windows/macOS | 窗口、进程、系统权限、通知 |
| Web | DOM、缓存、Cookie、浏览器 |
| Android/iOS | 设备权限、前后台、生命周期、真机 |

## 6. 多端协作

测试：

- 多用户。
- 多端。
- 事件同步。
- 断线恢复。
- 重复消息。
- 权限。
- Undo/Redo。

UI 流程共享状态时使用 serial，不要全部并行。

---

# 第八部分：Docker 和 CI/CD

## 1. Docker 解决什么

```text
固定 Python 版本
固定依赖
固定浏览器和系统库
统一 CI 和本地环境
隔离测试服务
```

## 2. 镜像和容器

镜像：

- 不可变构建产物。
- 包含代码和依赖。

容器：

- 镜像的运行实例。
- 结束后销毁。

## 3. 多阶段构建

```text
base
├── app
└── automation
```

automation 镜像通常包含：

- Python。
- pytest。
- 浏览器运行时。
- Playwright/httpx。
- 测试代码。

## 4. 报告外置

容器退出后不能依赖本地文件，必须：

- volume 挂载。
- artifact 上传。
- 对象存储。
- Allure/JUnit 平台。

## 5. CI 流水线

```text
checkout
-> lint
-> unit
-> build
-> provision environment
-> healthcheck
-> api tests
-> ui tests
-> report
-> gate
-> notify
```

## 6. GitHub Actions、Jenkins、GitLab CI、Azure

共同点：

- 触发。
- runner/agent。
- stage/job。
- 环境变量/secret。
- cache。
- artifact。
- gate。

面试不要死背 YAML，讲清通用模型和迁移能力。

## 7. Secret

- secret manager 或 CI secret。
- 不写 Git。
- 不写镜像。
- 不写 Allure。
- 不写日志。
- 不进入 AI 上下文。

---

# 第九部分：性能测试

## 1. 性能测试类型

负载：

> 在预期负载下验证系统是否稳定。

压力：

> 超过正常负载后观察退化、恢复和错误。

峰值：

> 短时间流量突增。

耐久：

> 长时间运行观察内存、连接和稳定性。

## 2. 指标

- RPS/TPS。
- 平均、P50、P95、P99 延迟。
- 错误率。
- CPU、内存、磁盘、网络。
- 连接池、线程池、队列。

## 3. 设计性能测试

```text
业务模型
-> 关键链路
-> 并发和到达率
-> 数据准备
-> 基线和阈值
-> 压测执行
-> 应用/系统监控
-> 瓶颈分析
-> 报告
```

## 4. 常见追问

### 为什么只看平均响应时间不够？

> 平均值会掩盖少量极慢请求，P95/P99 更能反映尾部延迟和用户体验。

### 性能测试数据和生产环境怎么处理？

> 使用独立测试数据，不在未授权生产环境压测；生产巡检只做最小只读 smoke。

### 发现错误率高怎么排查？

> 先区分测试机、网络、应用、数据库和外部依赖；结合 RPS、延迟、资源、错误码和日志定位。

---

# 第十部分：缺陷分析与质量判断

## 1. 缺陷报告

```text
标题
版本
平台
环境
前置条件
复现步骤
期望结果
实际结果
日志/截图/请求响应
影响范围
```

## 2. 失败分类

```text
环境：服务、网络、DNS、依赖
配置：地址、secret、开关、只读
产品断言：业务行为或契约不符
框架：fixture、客户端、页面对象
未知：证据不足
```

## 3. 严重级和优先级

严重级看影响：

- 数据丢失。
- 安全越权。
- 核心功能不可用。
- 性能严重退化。

优先级看当前版本和业务：

- 是否阻塞发布。
- 是否有替代方案。
- 影响用户数量。

## 4. 回归范围

```text
原缺陷复现
影响接口和页面
相邻业务
权限和异常路径
关键 smoke/E2E
数据清理
```

## 5. 上线判断

> 核心流程通过，关键缺陷关闭或有明确风险接受，回归覆盖变更，自动化 smoke 通过，性能和稳定性无退化，已知问题和回滚明确。

---

# 第十一部分：RTC 和 AI

## 1. RTC 真实边界

你说：

> 我负责 SDK 基础功能、多端接入和测试矩阵；参与音视频质量和网络稳定性指标的采集、清洗、基线对比和报告分析。底层协议和算法不是我的主要方向。

不要说：

> 我精通 WebRTC、RTP/RTCP、编解码和弱网优化。

## 2. 数据清洗

```text
统一字段
-> 时间窗对齐
-> 缺失值处理
-> 异常值识别
-> 设备和场景分组
-> 基线对比
-> 报告
```

## 3. AI 使用

适合：

- 代码理解。
- 调用链分析。
- 测试场景草稿。
- 脚本草稿。
- Bug 初步分析。

不适合：

- 运行时断言。
- 自动改生产权限。
- 处理 token/生产数据。
- 自动关闭缺陷。

AI 输出必须经过：

```text
人工 review
静态检查
专项测试
完整回归
安全检查
```

---

# 第十二部分：行为面试

## 1. 质量改进

```text
问题现象
-> 影响范围
-> 根因
-> 分层措施
-> 结果
-> 沉淀
```

## 2. 开发分歧

> 用需求、日志、接口、截图和复现证据对齐，不把讨论变成个人判断；产品预期不清时请产品确认。

## 3. 漏测

> 先止损，再复盘需求、风险、用例和自动化缺口，补回归和监控，不只写“下次注意”。

## 4. 紧急版本

> 收敛高风险路径，验证核心功能和回滚条件；无法覆盖的范围形成风险记录并加强上线监控。

## 5. 带新人

> 先讲业务和测试边界，再带完整 API/UI/Bug 流程，让新人自己实现，再从断言、数据、清理和可诊断性 review。

---

# 第十三部分：每章练习清单

## Python

- [ ] 写一个统计日志状态的函数。
- [ ] 写一个去重并按数量排序的函数。
- [ ] 写一个可配置重试装饰器。
- [ ] 写一个上下文管理器。
- [ ] 写一个 dataclass 测试数据模型。
- [ ] 写一个生成器逐行读取日志。
- [ ] 写一个 YAML 配置加载器。
- [ ] 写一个递归脱敏函数。
- [ ] 用线程池并发调用 10 个模拟接口。
- [ ] 用 asyncio 并发调用 10 个模拟接口。

## pytest

- [ ] 写 session fixture。
- [ ] 写 function fixture。
- [ ] 写 yield teardown。
- [ ] 写参数化测试。
- [ ] 注册 marker。
- [ ] 写失败附件 hook。
- [ ] 用 `-k`、`-m`、`--maxfail` 运行。

## API

- [ ] 写带 token 的 API Client。
- [ ] 写登录和 401 测试。
- [ ] 写 422 参数校验测试。
- [ ] 写 MockTransport 测试。
- [ ] 写 JSON Schema 契约测试。
- [ ] 写数据创建和清理 fixture。

## UI

- [ ] 写 BasePage。
- [ ] 写 LoginPage。
- [ ] 写显式等待。
- [ ] 写失败截图。
- [ ] 写 BrowserContext 隔离测试。

## CI/CD

- [ ] 写一个测试 Dockerfile。
- [ ] 写一个 Compose 文件启动 app 和 tests。
- [ ] 画 GitHub Actions 流水线。
- [ ] 画 Jenkins 流水线。
- [ ] 解释 secret、artifact、cache 和 gate。

## 性能和质量

- [ ] 写一个负载测试方案。
- [ ] 解释 P95、错误率和资源指标。
- [ ] 写一个缺陷报告。
- [ ] 写一个版本准入判断。

---

# 第十四部分：高频追问速答

### 为什么不在测试里直接写 httpx？

> 测试层应描述业务，HTTP 路径、鉴权和异常应封装在 Client/Service，否则接口变化会扩散到全部测试。

### 为什么框架要分层？

> 让业务、基础设施和测试场景解耦；变化影响局部，新增产品通过适配层接入。

### 为什么需要 fixture？

> 统一资源创建、依赖注入和清理，避免每条测试重复写登录、token、数据准备和浏览器管理。

### 为什么要清理测试数据？

> 防止测试之间污染、并行冲突、数据库膨胀和后续执行误判。清理后还要验证不存在。

### 为什么 UI 自动化不稳定？

> 定位脆弱、等待不明确、数据共享、页面异步和环境影响。应使用稳定定位、显式等待、隔离 context、关键流程 serial 和失败证据。

### 为什么有些测试串行？

> 共享业务状态、真实设备和跨层流程不能安全并行。API 独立测试可以并行，关键 UI/E2E 应单独通道。

### 为什么不重试 AssertionError？

> 断言失败可能是产品缺陷、错误预期或框架问题。重试只会掩盖根因。只重试瞬时传输错误。

### 如何保证测试数据唯一？

> UUID、时间戳、租户/用户隔离和 API 创建；teardown 清理并验证。

### 如何判断失败是产品还是环境？

> 先看是否获得响应、服务健康和依赖状态，再看断言、契约、数据和版本差异；保留 trace、日志和请求响应。

### 如何做可测试性建议？

> 从接口契约、错误码、日志、trace、稳定定位、测试数据创建/清理、依赖隔离和 healthcheck 角度提出设计建议。

---

# 第十五部分：三周训练表

## 第一周：Python 和 pytest

目标：

- 能写 10 个基础练习。
- 能解释 20 个 Python 追问。
- 能写 fixture 和 hook 小例子。

## 第二周：框架、API、UI、CI/CD

目标：

- 画出 API/UI 框架调用链。
- 写一个 API Client 和 MockTransport 测试。
- 写一个 Page Object 和失败截图。
- 画出 Docker + CI 流水线。

## 第三周：测试理论、性能、RTC、AI 和模拟

目标：

- 完成测试策略、性能方案、缺陷报告。
- 准备 5 个行为面试故事。
- 完成 3 轮模拟面试。
- 只保留三条主线：测试体系、Python 框架、工程化交付。

---

# 第十六部分：最终自测

## Python

如果面试官问：

> 你为什么用 dataclass，而不是普通 dict？

能回答：

> dict 适合动态 JSON，dataclass 适合测试内部固定结构，字段和类型更清晰，冻结对象减少误改。外部配置或接口校验用 Pydantic 更合适。

## pytest

如果问：

> fixture 和普通函数有什么区别？

能回答：

> fixture 由 pytest 通过依赖注入调用，负责资源生命周期和 teardown；普通函数要自己调用和清理。session 用于共享昂贵资源，function 用于隔离测试状态。

## API

如果问：

> 为什么不把 4xx 都抛异常？

能回答：

> 测试需要主动验证错误状态和业务错误信息，框架应返回原始 Response；只有没有获得 HTTP 响应的传输错误才转换为框架异常。

## CI

如果问：

> CI 失败了怎么办？

能回答：

> 先定位阶段，再看是构建、服务健康、环境、数据、产品断言还是用例；保留日志和报告，确认根因后再修复，不先无限重跑。

## 质量

如果问：

> 你如何判断版本可以上线？

能回答：

> 核心流程通过、关键缺陷关闭或有明确风险接受、回归覆盖变更、自动化 smoke 通过、性能和稳定性无明显退化，已知问题、监控和回滚明确。

---

# 第十七部分：工业软件质量专项

## 1. 工业场景的测试关注点

即使没有直接的工业领域经历，也要理解这类系统的测试要求：

```text
可靠性和安全性
需求、版本和缺陷的可追溯性
配置和数据兼容
升级和回滚
长期运行稳定性
变更影响和风险回归
证据留存和审计
```

## 2. 测试策略

```text
识别高风险和不可逆操作
-> 设计分层测试
-> 准备独立数据和可回滚环境
-> 验证核心功能、异常和恢复
-> 保存版本、环境、日志、请求和质量证据
-> 用风险记录驱动发布判断
```

## 3. 没有工业经验时的回答

> 我没有传统工业设备或工业控制岗位的直接经验，但做过复杂的多端协作、SDK、实时音视频和跨平台系统。我在这些项目中处理过长链路、状态同步、断线恢复、版本回归和失败证据。测试方法、Python 自动化、CI/CD 和问题定位能力可以迁移；我会诚实说明边界，并快速学习具体产品、术语和安全要求。

## 4. 可测试性建议

- 需求有明确验收条件和异常分支。
- 接口有稳定契约和错误码。
- 关键操作有日志、trace 和审计记录。
- 测试数据可以创建和清理。
- 外部依赖可以隔离或模拟。
- 系统提供 healthcheck 和版本信息。
- 高风险操作有权限和回滚机制。
- 产品支持升级和兼容矩阵验证。

## 5. 英文文档模板

```text
Bug report

Title:
Environment:
Version:
Preconditions:
Steps to reproduce:
Expected result:
Actual result:
Evidence:
Impact:
Suggested owner:
```

---

# 结语

真正能抗追问的准备不是记住更多名词，而是掌握以下闭环：

```text
测试问题
-> Python 实现
-> pytest 组织
-> API/UI 验证
-> 数据清理
-> CI 执行
-> 报告和缺陷
-> 质量判断
```

如果每一层都能写出代码、解释边界、说明为什么这样做，并且能举出项目中的真实例子，面试就不会停留在“听说过”，而会进入“你确实做过”的层面。
