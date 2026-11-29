# Automation 自动化测试框架阶梯式学习手册

## 文档信息

- 项目路径：`E:\python-pytest-ci-cd-ui-api`
- 自动化框架路径：`automation/`
- 目标读者：没有框架开发经验、但希望系统学会自动化测试的手工测试人员
- 编写依据：当前仓库中的实际代码、配置、测试和运行手册
- 建议节奏：5 个学习阶段，每阶段建议 1 周；可根据个人基础缩短或延长
- 学习原则：先本地测试，再 API/UI，再数据与报告，最后 Docker 和 CI

相关文档：

- [框架结构关系图](framework-architecture.md)
- [全部功能模块说明](framework-modules.md)
- [完整使用与维护手册](framework-user-manual.md)
- [日常运行手册](runbook.md)

## 使用说明

这份手册不是 API 字典，而是有先后依赖的学习课程。

建议按以下顺序阅读：

```text
阶段 1：pytest 和 fixture
→ 阶段 2：API 服务与 UI 页面对象
→ 阶段 3：数据、数据库、trace 和报告
→ 阶段 4：并行、串行、三通道和 Docker
→ 阶段 5：GitHub Actions 与长期维护
```

每一阶段都包含：

1. 学习目标。
2. 新概念。
3. 对应真实文件。
4. 代码讲解。
5. 操作练习。
6. 常见误区。
7. 阶段验收。

遇到以下情况不要凭猜测继续：

- 看到的代码与文档说明不一致。
- 测试数量、环境或命令结果与文档不一致。
- 同一个概念有多个可能解释。
- 修改后出现无法判断归属的错误。

应先记录：

```text
执行的命令：
完整错误信息：
相关文件：
最近修改：
环境：
```

然后以实际代码和可复现结果为准。

# 第 0 章：先建立正确的心智模型

## 1. 自动化测试不是“写代码点页面”

手工测试：

```text
打开页面
→ 输入账号
→ 点击登录
→ 创建订单
→ 查看结果
→ 判断是否符合预期
```

自动化测试：

```text
pytest 发现测试函数
→ fixture 准备用户、页面和客户端
→ page object 或 service 执行业务动作
→ assert 和 expect 检查结果
→ fixture teardown 清理数据
→ hook 生成报告
```

手工步骤没有消失，而是被拆到了不同层。

## 2. 框架的四个基本层次

```text
tests/      描述业务场景和断言
    ↓
services/   API 业务封装
pages/      UI 页面封装
    ↓
core/       HTTP、浏览器、trace、日志、报告、安全
    ↓
app/        被测系统
```

测试用例应该像业务步骤：

```python
response = order_service.create_order(
    title="测试订单",
    amount=99.5,
    status="pending",
)

assert response.status_code == 201
```

测试用例不应该直接这样写：

```python
httpx.post(
    "http://127.0.0.1:8000/api/orders",
    headers={"Authorization": "Bearer ..."},
    json={...},
)
```

后者会导致：

- URL 分散在每个测试中。
- 鉴权逻辑重复。
- 日志和 trace 不统一。
- 接口变更需要修改大量测试。

## 3. 什么叫“纵向业务”

纵向业务是从用户功能向下贯通：

```text
登录
→ LoginPage 或 AuthService
→ 登录 API/UI
→ FastAPI
→ SQLite
```

```text
创建订单
→ OrderPage 或 OrderService
→ 订单 API/UI
→ FastAPI
→ SQLite
```

纵向关注：

```text
某个具体业务功能是否工作
```

## 4. 什么叫“横向能力”

横向能力会包住所有业务测试：

```text
环境配置
鉴权和 token
日志与脱敏
trace_id
请求历史
请求限流
熔断
失败截图
Allure
flaky 分类
数据清理
并行
CI
```

示意：

```text
           配置 / trace / 日志 / 报告
                      ↓
登录测试  ─→ 业务 ─→ API/UI ─→ 被测系统
订单测试  ─→ 业务 ─→ API/UI ─→ 被测系统
数据测试  ─→ DB   ─→ SQLite
                      ↑
               清理 / 限流 / 安全
```

为什么叫“横向”：

- 它不属于某个订单或登录功能。
- 多个测试共享同一套能力。
- 修改一次，会影响所有测试。

## 5. 新手学习边界

需要理解：

- pytest 如何发现测试。
- fixture 如何准备资源。
- service/page object 如何封装。
- APIClient 如何发请求。
- 数据和清理如何处理。
- 报告如何定位失败。
- Docker 和 CI 如何运行这些命令。

暂时不需要理解：

- pytest 插件系统内部源码。
- Playwright 内部浏览器协议。
- httpx 内部连接池实现。
- FastAPI/Starlette 内部路由原理。
- Docker 底层 namespace 和 cgroup。
- SQLite B 树实现。

原则：

> 到第三方库边界就停止，只理解本项目如何调用它。

# 阶段 1：pytest 与 fixture 地基

## 1. 阶段目标

学完后应能：

- 启动本地被测系统。
- 看懂一个 pytest 测试文件。
- 使用 assert。
- 理解 marker。
- 理解 fixture 参数注入。
- 理解 setup 和 teardown。
- 运行单文件、单测试和 marker。
- 找到 HTML 报告。

## 2. 环境准备

### 2.1 启动被测系统

```powershell
cd E:\python-pytest-ci-cd-ui-api
.\start.ps1
```

确认：

- http://127.0.0.1:8000/
- http://127.0.0.1:8000/docs

### 2.2 自动化依赖

```powershell
cd E:\python-pytest-ci-cd-ui-api\automation
uv sync --frozen
uv lock --check
```

这里使用的是 `automation/.venv`，不是根目录 `venv`。

## 3. pytest 如何发现测试

`pytest.ini` 规定：

```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
```

因此：

```text
tests/api/test_auth.py
```

会被发现，而：

```text
tests/api/auth_test.py
tests/api/check_auth.py
```

不会被默认发现。

测试函数：

```python
def test_register_returns_authenticated_user(
    auth_service: AuthService,
    auth_user: dict[str, str],
) -> None:
    response = auth_service.register(
        username=auth_user["username"],
        password=auth_user["password"],
    )
    assert response.status_code == 201
```

会被发现。

## 4. 最小测试代码

真实文件：

`automation/tests/test_smoke.py`

```python
"""阶段一的框架冒烟用例。"""

import pytest

pytestmark = pytest.mark.smoke


def test_pytest_can_collect_and_run() -> None:
    """确认 pytest 能发现用例并执行普通断言。"""
    assert 2 + 2 == 4
```

逐段解释：

### `import pytest`

使用 pytest 的 marker、fixture 和测试机制。

### `pytestmark = pytest.mark.smoke`

给整个模块的测试打 smoke 标签。

等价于每条测试都有自己的 smoke marker。

### 函数名从前缀 `test_` 开始

pytest 才能发现。

### `assert 2 + 2 == 4`

表达式为真：

```text
测试通过
```

表达式为假：

```text
抛出 AssertionError
测试失败
```

## 5. assert 的阅读方法

真实文件：

`automation/tests/test_assertions.py`

```python
def test_strip_removes_surrounding_spaces() -> None:
    actual = "  smoke  ".strip()
    expected = "smoke"

    assert actual == expected
```

阅读步骤：

1. `actual` 是实际结果。
2. `expected` 是预期结果。
3. `assert` 比较两者。

更好的测试会先准备清晰的实际值和预期值：

```text
actual   = 被测代码结果
expected = 手工测试预期
```

成员断言：

```python
allowed_statuses = {"pending", "paid", "shipped", "done", "canceled"}
assert "paid" in allowed_statuses
```

大小断言：

```python
amount = 99.5
assert amount > 0
```

整体比较：

```python
assert order == expected
```

整体比较适合小对象，但失败时不容易知道具体字段；字段较多时逐字段断言更清晰。

## 6. marker 是什么

marker 是测试标签。

```python
pytestmark = [
    pytest.mark.regression,
    pytest.mark.smoke,
]
```

本项目 marker：

| marker | 含义 |
|---|---|
| `smoke` | 快速基础检查 |
| `regression` | 更广的业务回归 |
| `serial` | 必须串行执行 |
| `known_flaky` | 已登记的不稳定用例 |
| `flaky` | pytest-rerunfailures 提供的重试配置 |

运行：

```powershell
uv run pytest -m smoke -v --env=dev
uv run pytest -m regression -v --env=dev
uv run pytest -m serial -v --env=dev
```

`--strict-markers` 意味着：

```text
未注册的 marker 拼写会直接报错
```

这能防止：

```python
pytest.mark.regresion  # 拼错
```

被 pytest 静默忽略。

## 7. fixture 是什么

fixture 是测试前自动准备、测试后自动清理的资源。

测试：

```python
def test_first_case_receives_context(
    function_context: dict[str, str],
) -> None:
    assert function_context["scope"] == "function"
```

测试函数没有手工调用 `function_context()`。

pytest 看到参数名：

```text
function_context
```

就去找同名 fixture。

真实 fixture：

```python
@pytest.fixture(scope="function")
def function_context(
    session_context: dict[str, str],
) -> Iterator[dict[str, str]]:
    print("[fixture setup] function_context")
    yield {
        "scope": "function",
        "suite_id": session_context["suite_id"],
    }
    print("[fixture teardown] function_context")
```

执行顺序：

```text
setup 中 yield 之前
→ yield 出一个值
→ pytest 把值注入测试参数
→ 测试执行
→ 测试结束
→ yield 之后 teardown
```

## 8. fixture scope

| scope | 生命周期 |
|---|---|
| `function` | 每条测试开始和结束 |
| `class` | 每个测试类一次 |
| `module` | 每个测试模块一次 |
| `session` | 整个 pytest 会话一次 |

本项目例子：

```text
settings        session
api_client      session
browser_manager session
db_client       session

page            function
auth_user       function
token           function
order_service   function
test_trace      function
```

设计思路：

- 昂贵资源尽量 session 复用，例如浏览器和连接池。
- 容易互相污染的资源使用 function，例如页面、用户和 token。

## 9. 参数化

真实文件：

`automation/tests/test_parametrize.py`

```python
@pytest.mark.parametrize(
    ("title", "amount", "expected_valid"),
    [
        ("正常订单", 99.5, True),
        ("最小正金额", 0.01, True),
        ("   ", 99.5, False),
        ("零金额", 0, False),
        ("负金额", -1, False),
    ],
    ids=[
        "normal-order",
        "minimum-positive-amount",
        "blank-title",
        "zero-amount",
        "negative-amount",
    ],
)
def test_order_candidate_validation(
    title: str,
    amount: float,
    expected_valid: bool,
) -> None:
    is_valid = bool(title.strip()) and amount > 0
    assert is_valid is expected_valid
```

设计思路：

```text
一条测试逻辑
→ 多组输入
→ 每组独立报告
```

这比复制五条几乎相同的测试更容易维护。

## 10. 常用命令

```powershell
# 所有测试
uv run pytest -v --env=dev

# 单文件
uv run pytest tests/api/test_auth.py -v --env=dev

# 单个测试
uv run pytest `
  tests/api/test_auth.py::test_login_returns_token `
  -v `
  --env=dev

# 名称筛选
uv run pytest -k "login and not ui" -v --env=dev

# marker
uv run pytest -m smoke -v --env=dev

# 首个失败停止
uv run pytest -x -v --env=dev

# 显示 fixture setup/teardown
uv run pytest `
  tests/test_fixtures.py `
  -vv -s --setup-show --env=dev
```

## 11. 阶段 1 练习

### 练习 1

运行：

```powershell
uv run pytest tests/test_smoke.py -v --env=dev
```

回答：

- 文件为什么会被发现？
- 函数为什么会被发现？
- `smoke` marker 来自哪里？

### 练习 2

运行：

```powershell
uv run pytest -m smoke -v --env=dev
```

解释为什么执行数量与全量不同。

### 练习 3

运行：

```powershell
uv run pytest tests/test_parametrize.py -vv --env=dev
```

观察一个函数为什么展开成多个测试项。

## 12. 阶段 1 常见误区

### 误区：直接执行全局 pytest

错误：

```powershell
pytest -v
```

可能使用全局 Python，缺少项目插件。

正确：

```powershell
uv run pytest -v --env=dev
```

### 误区：fixture 是普通函数

fixture 不靠手动调用，靠参数名注入。

### 误区：yield 前后没有意义

`yield` 前是 setup，`yield` 后是 teardown。

## 13. 阶段 1 验收

- [ ] 能启动 app。
- [ ] 能运行 smoke 测试。
- [ ] 能解释 `test_*` 命名。
- [ ] 能解释 assert。
- [ ] 能解释 smoke/regression/serial marker。
- [ ] 能用 `--setup-show` 观察 fixture。
- [ ] 知道 function 和 session fixture 的区别。
- [ ] 知道必须使用 `uv run pytest`。

# 阶段 2：API service 与 UI 页面对象

## 1. 阶段目标

学完后应能：

- 理解为什么测试不直接发 HTTP。
- 读懂 `AuthService` 和 `OrderService`。
- 理解 `APIClient` 的请求主链。
- 理解 Bearer token 如何加入请求。
- 理解 page object 为什么存在。
- 能沿着一条 UI 测试追到前端和后端。
- 能读懂一条混合 E2E。

## 2. API 三层结构

```text
测试层
tests/api/test_auth.py
    ↓
业务封装层
services/auth_service.py
    ↓
基础设施层
core/api_client.py
    ↓
HTTP
httpx.Client
    ↓
被测系统
FastAPI
```

为什么需要三层：

```text
测试层：业务步骤和断言
service：接口路径、payload、认证头
client：HTTP、日志、trace、限流、熔断、异常
```

如果所有代码都写在测试里，会有：

- 每条测试重复 URL。
- 每条测试重复 Bearer token。
- 日志格式不统一。
- 失败时没有统一请求上下文。
- 接口路径变化要改很多测试。

## 3. `AuthService`

真实文件：

`automation/services/auth_service.py`

### 3.1 路径常量

```python
class AuthService:
    REGISTER_PATH = "/api/auth/register"
    LOGIN_PATH = "/api/auth/login"
```

设计思路：

```text
接口路径集中声明
→ 测试中不出现路径字符串
→ 路径变化只改 service
```

### 3.2 注册

```python
def register(
    self,
    username: str,
    password: str,
) -> httpx.Response:
    return self.api_client.post(
        self.REGISTER_PATH,
        json_body={
            "username": username,
            "password": password,
        },
    )
```

逐段解释：

- 输入业务账号密码。
- 组装 JSON body。
- 调用 APIClient。
- 返回原始 `httpx.Response`。

为什么返回原始 Response：

测试需要自主断言：

```text
201 注册成功
409 用户名重复
422 参数不合法
401 密码错误
```

如果 service 遇到 409 就自动抛异常，测试就无法方便地验证失败场景。

### 3.3 登录

```python
def login(
    self,
    username: str,
    password: str,
) -> httpx.Response:
    return self.api_client.post(
        self.LOGIN_PATH,
        json_body={
            "username": username,
            "password": password,
        },
    )
```

与注册类似，但测试重点通常是：

```text
200 + token
401 + 错误信息
```

### 3.4 获取 token

```python
def get_token(
    self,
    username: str,
    password: str,
) -> str:
    response = self.login(username, password)
    body = self._read_response_body(response)
```

它要求：

```text
状态码必须是 200
响应必须是 JSON 对象
token 必须是非空字符串
```

不满足时抛：

```python
APIResponseError
```

设计思路：

```text
测试可以接受 401 并做断言
但“自动准备 token”的流程不能继续
→ get_token 失败必须明确抛异常
```

## 4. `OrderService`

真实文件：

`automation/services/order_service.py`

### 4.1 构造

```python
def __init__(self, api_client: APIClient, token: str) -> None:
    normalized_token = token.strip()
    if not normalized_token:
        raise ValueError("订单服务需要非空 token")

    self.api_client = api_client
    self.token = normalized_token
```

设计思路：

```text
OrderService 只接受已经可用的 token
不负责注册
不负责登录
不负责刷新
```

职责分离：

```text
AuthService      处理账号和登录
TokenManager     管理 token 缓存和刷新
OrderService     使用 token 访问订单接口
```

### 4.2 创建订单

```python
@allure.step("创建订单")
def create_order(
    self,
    title: str,
    amount: float,
    status: str = "pending",
) -> httpx.Response:
    return self.api_client.post(
        self.ORDERS_PATH,
        json_body={
            "title": title,
            "amount": amount,
            "status": status,
        },
        headers=self._auth_headers(),
    )
```

关键点：

- `@allure.step` 让报告显示业务步骤。
- `_auth_headers()` 集中生成 Bearer token。
- 返回原始 Response。

### 4.3 查询列表

```python
def list_orders(
    self,
    *,
    page: int = 1,
    page_size: int = 10,
    query: str | None = None,
) -> httpx.Response:
    params: dict[str, Any] = {
        "page": page,
        "page_size": page_size,
    }
    if query:
        params["q"] = query

    return self.api_client.get(
        self.ORDERS_PATH,
        params=params,
        headers=self._auth_headers(),
    )
```

参数映射：

```text
Python 业务参数 query
→ HTTP 查询参数 q
```

后端：

```python
q: str | None = Query(default=None)
```

当 `query="订单"`：

```text
GET /api/orders?page=1&page_size=10&q=订单
```

当 `query=None`：

```text
GET /api/orders?page=1&page_size=10
```

### 4.4 查询详情、修改、删除

```python
def get_order(self, order_id: int) -> httpx.Response:
    return self.api_client.get(
        self._order_path(order_id),
        headers=self._auth_headers(),
    )
```

```python
def update_order(
    self,
    order_id: int,
    *,
    title: str | None = None,
    amount: float | None = None,
    status: str | None = None,
) -> httpx.Response:
    payload = {
        key: value
        for key, value in {
            "title": title,
            "amount": amount,
            "status": status,
        }.items()
        if value is not None
    }
    return self.api_client.put(
        self._order_path(order_id),
        json_body=payload,
        headers=self._auth_headers(),
    )
```

```python
def delete_order(self, order_id: int) -> httpx.Response:
    return self.api_client.delete(
        self._order_path(order_id),
        headers=self._auth_headers(),
    )
```

部分修改设计：

```text
参数为 None
→ 不加入 payload
→ 后端保持原值
```

这使测试可以验证“只修改金额时标题不变”。

### 4.5 Bearer token

```python
def _auth_headers(self) -> dict[str, str]:
    return {
        "Authorization": f"Bearer {self.token}",
    }
```

测试不重复写认证头，减少泄露和错误。

## 5. `APIClient`

真实文件：

`automation/core/api_client.py`

### 5.1 构造

```python
def __init__(
    self,
    base_url: str = DEFAULT_BASE_URL,
    timeout: float | httpx.Timeout = DEFAULT_TIMEOUT_SECONDS,
    default_headers: Mapping[str, str] | None = None,
    verify_ssl: bool = True,
    read_only: bool = True,
    min_request_interval_seconds: float = 0.0,
    circuit_failure_threshold: int = 3,
    circuit_recovery_seconds: float = 30.0,
    transport: httpx.BaseTransport | None = None,
) -> None:
```

配置来源：

```text
base_url
timeout
SSL
read_only
限流
熔断
MockTransport
```

### 5.2 请求主链

```python
def request(self, method, path, *, params=None, json_body=None, headers=None):
```

执行顺序：

```text
规范化路径
→ 只读检查
→ 熔断检查
→ 限流等待
→ 开始耗时计时
→ 注入 trace
→ 合并 headers
→ 构造请求上下文
→ 写日志
→ Allure 请求附件
→ httpx 发请求
→ 记录熔断成功/失败
→ 计算耗时
→ 构造响应上下文
→ 写日志
→ Allure 响应附件
→ 记录请求历史
→ 返回 Response
```

### 5.3 只读

```python
if self.read_only and method not in READ_ONLY_METHODS:
    raise ReadOnlyViolationError(
        method=method,
        url=request_url,
    )
```

安全方法：

```text
GET
HEAD
OPTIONS
```

生产配置：

```yaml
read_only: true
```

因此生产 smoke 即使误写 POST，请求也不会进入网络。

### 5.4 熔断和限流

```python
self.circuit_breaker.before_request(
    method=method,
    url=request_url,
)
self.rate_limiter.wait()
```

为什么先熔断后限流：

- 熔断已打开时立即失败。
- 不应该先等待一段时间再告诉请求被拒绝。

### 5.5 trace

```python
trace = get_trace_context()
request_headers.update(trace.headers)
```

发送：

```text
X-Trace-ID
X-Traffic-Tag
```

调用方即使传同名 header，也会被框架值覆盖。

### 5.6 4xx/5xx 与传输异常

```text
HTTP 4xx/5xx
→ 已收到 HTTP 响应
→ APIClient 返回 Response

httpx.HTTPError
→ 没有获得正常 HTTP 响应
→ 抛 APITransportError
```

这是为什么测试可以断言：

```python
assert response.status_code == 401
```

而不用捕获异常。

## 6. API 测试实例

真实文件：

`automation/tests/api/test_auth.py`

```python
def test_login_rejects_wrong_password(
    auth_service: AuthService,
    auth_user: dict[str, str],
) -> None:
    register_response = auth_service.register(
        username=auth_user["username"],
        password=auth_user["password"],
    )
    assert register_response.status_code == 201

    login_response = auth_service.login(
        username=auth_user["username"],
        password="wrong-password",
    )

    assert login_response.status_code == 401
    assert login_response.json()["detail"] == "用户名或密码错误"
```

调用链：

```text
test
→ AuthService.register
→ APIClient.post
→ FastAPI
→ SQLite

test
→ AuthService.login
→ APIClient.post
→ FastAPI
→ 401
```

测试没有：

- 拼 URL。
- 创建 httpx.Client。
- 手工记录响应。

## 7. UI 页面对象

真实文件：

- `automation/pages/base_page.py`
- `automation/pages/login_page.py`
- `automation/pages/order_page.py`

### 7.1 `BasePage`

```python
class BasePage:
    def __init__(
        self,
        page: Page,
        *,
        timeout_ms: int = DEFAULT_TIMEOUT_MS,
        screenshot_dir: str | Path = DEFAULT_SCREENSHOT_DIR,
    ) -> None:
        self.page = page
        self.timeout_ms = timeout_ms
        self.screenshot_dir = Path(screenshot_dir)
```

它不包含订单业务，只包含通用页面动作：

```text
goto
by_test_id
wait_for_visible
click
fill
text
select_option
screenshot
```

`by_test_id`：

```python
return self.page.get_by_test_id(test_id)
```

这依赖前端稳定属性：

```html
data-testid="auth-username"
```

`click`：

```python
expect(locator).to_be_visible()
expect(locator).to_be_enabled()
locator.click()
```

设计思路：

```text
先等待可交互
→ 再执行动作
```

不用固定 `sleep`。

### 7.2 `LoginPage`

元素集中声明：

```python
AUTH_TITLE = "auth-title"
USERNAME_INPUT = "auth-username"
PASSWORD_INPUT = "auth-password"
SUBMIT_BUTTON = "auth-submit"
```

业务动作：

```python
def submit_credentials(self, username, password):
    self.fill(self.USERNAME_INPUT, username)
    self.fill(self.PASSWORD_INPUT, password)
    self.click(self.SUBMIT_BUTTON)
```

### 7.3 `OrderPage`

新增：

```python
def create_order(self, *, title, amount, status):
    self.fill(self.TITLE_INPUT, title)
    self.fill(self.AMOUNT_INPUT, str(amount))
    self.select_option(self.STATUS_SELECT, status)
    self.click(self.SUBMIT_BUTTON)
    return self.wait_for_order(
        title=title,
        amount=amount,
        status=status,
    )
```

查询行：

```python
def order_rows(self, title: str) -> Locator:
    return self.by_test_id(self.ORDER_ITEM).filter(has_text=title)
```

等待订单：

```python
expect(row).to_have_count(1)
expect(row).to_be_visible()
expect(row.locator("td").nth(1)).to_have_text(title)
```

设计思路：

```text
定位和显式等待集中在 page object
测试只表达业务步骤
```

## 8. UI 测试实例

真实文件：

`automation/tests/ui/test_login_ui.py`

```python
def test_ui_login_success_shows_orders_panel(
    login_page: LoginPage,
    auth_user: dict[str, str],
    token: str,
) -> None:
    assert token

    login_page.open()
    login_page.submit_credentials(
        username=auth_user["username"],
        password=auth_user["password"],
    )
    login_page.wait_until_logged_in(auth_user["username"])

    assert login_page.text("user-greeting") == (
        f"你好，{auth_user['username']}（user）"
    )
```

为什么需要 `token`：

```text
token fixture
→ 注册用户
→ 获取 token
→ 确保 UI 登录前用户已经存在
```

## 9. 混合 E2E

真实文件：

`automation/tests/e2e/test_user_journey.py`

核心结构：

```text
UI 登录
UI 创建订单
API 查询订单
JSON Schema
DB 存在性
API 详情
UI 搜索
API 删除
API 404
DB 不存在
UI 不存在
```

重要调用：

```python
order_page.create_order(
    title=order_data.title,
    amount=order_data.amount,
    status=order_data.status,
)
```

这是浏览器链：

```text
OrderPage
→ BasePage
→ Playwright
→ Chromium
→ app.js
→ fetch API
```

而：

```python
list_response = order_service.list_orders(
    page=1,
    page_size=10,
    query=order_data.title,
)
```

是 Python API 链：

```text
OrderService
→ APIClient
→ httpx
→ FastAPI
```

同一条测试里有两个独立请求来源，这就是混合 E2E 的核心。

## 10. 阶段 2 练习

### 练习 1：解释 API 分层

从 `test_login_returns_token` 开始，手写调用链：

```text
test
→ ?
→ ?
→ ?
```

答案应包含：

```text
AuthService
APIClient
httpx
FastAPI
```

### 练习 2：解释 UI 分层

从 `test_ui_login_success_shows_orders_panel` 开始，写出：

```text
LoginPage
BasePage
Playwright
前端 app.js
FastAPI
```

### 练习 3：新增一条 API 测试

使用现有 fixture：

```python
from typing import Any

import pytest

from services import OrderService
from utils import OrderData

pytestmark = pytest.mark.regression


def test_created_order_can_be_retrieved(
    created_order: tuple[OrderData, dict[str, Any]],
    order_service: OrderService,
) -> None:
    expected, created = created_order

    response = order_service.get_order(created["id"])

    assert response.status_code == 200
    body = response.json()
    assert body["title"] == expected.title
    assert body["amount"] == pytest.approx(expected.amount)
    assert body["status"] == expected.status
```

运行：

```powershell
uv run pytest tests/api -v --env=dev
```

## 11. 阶段 2 常见误区

### 在测试中直接发 HTTP

错误：

```python
httpx.get("http://127.0.0.1:8000/api/orders")
```

正确：

```python
order_service.list_orders()
```

### 在测试中直接写 locator

错误：

```python
page.locator("#order-title").fill("订单")
```

正确：

```python
order_page.create_order(
    title=order_data.title,
    amount=order_data.amount,
    status=order_data.status,
)
```

### 把 UI 请求和 APIClient 混为一谈

UI 请求由 Chromium 发出，不经过 Python APIClient。

## 12. 阶段 2 验收

- [ ] 能解释 test → service → APIClient → API。
- [ ] 能解释 test → page object → Playwright → UI。
- [ ] 能说出 Bearer token 在哪一层加入。
- [ ] 能解释 4xx/5xx 为什么不抛传输异常。
- [ ] 能解释 `query` 到 `q` 的映射。
- [ ] 能追踪 UI 登录到 app.js 和 FastAPI。
- [ ] 能独立写出简单 API 测试。
- [ ] 能看懂混合 E2E 的两条请求分支。

# 阶段 3：测试数据、数据库、配置和报告

## 1. 阶段目标

学完后应能：

- 理解环境配置从哪里来。
- 理解动态测试数据为什么必须唯一。
- 理解 fixture setup/teardown 如何保证隔离。
- 使用 `DBClient` 验证数据真实存在或删除。
- 使用 JSON Schema 检查接口契约。
- 理解 token 缓存和刷新。
- 理解 trace_id、日志和请求历史。
- 理解 Allure 失败证据。
- 理解 flaky 分类。

## 2. 环境配置

### 2.1 配置文件

```text
automation/config/dev.yaml
automation/config/staging.yaml
automation/config/prod.yaml
```

dev：

```yaml
environment: dev
base_url: http://127.0.0.1:8000
timeout_seconds: 10
verify_ssl: true
read_only: false
traffic_tag: automation.dev
min_request_interval_seconds: 0
circuit_failure_threshold: 5
circuit_recovery_seconds: 5
```

字段解释：

| 字段 | 作用 |
|---|---|
| `environment` | 环境名 |
| `base_url` | UI/API 根地址 |
| `timeout_seconds` | HTTP 超时 |
| `verify_ssl` | SSL 证书校验 |
| `read_only` | 是否阻止写请求 |
| `traffic_tag` | 自动化流量标签 |
| `min_request_interval_seconds` | 请求最小间隔 |
| `circuit_failure_threshold` | 连续失败多少次打开熔断 |
| `circuit_recovery_seconds` | 熔断恢复窗口 |

### 2.2 环境变量覆盖

环境变量前缀：

```text
AUTOMATION_
```

例如：

```powershell
$env:AUTOMATION_BASE_URL = "http://127.0.0.1:8000"
$env:AUTOMATION_READ_ONLY = "true"
```

优先级：

```text
环境变量 > YAML
```

### 2.3 `Settings`

真实文件：

`automation/config/settings.py`

代码：

```python
class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="AUTOMATION_",
        case_sensitive=False,
        extra="forbid",
    )

    environment: EnvironmentName
    base_url: AnyHttpUrl
    timeout_seconds: float
    verify_ssl: bool
    read_only: bool
    traffic_tag: str
    min_request_interval_seconds: float
    circuit_failure_threshold: int
    circuit_recovery_seconds: float
    database_path: Path
```

设计思路：

- 用 Pydantic 做类型检查。
- 错误配置尽早失败。
- `extra="forbid"` 防止 YAML 拼错字段后默默忽略。

例如 YAML 错写：

```yaml
timeout_second: 10
```

会因为没有 `timeout_second` 字段而失败，而不是静默使用默认值。

### 2.4 执行档位

真实文件：

`automation/config/execution_profile.py`

策略：

```text
dev      → 默认 full，允许 full/regression/smoke
staging  → 默认 regression，允许 regression/smoke
prod     → 默认 smoke，只允许 smoke
```

设计思路：

```text
环境决定风险边界
suite 决定测试范围
```

生产只读和 smoke-only 是两层不同保护：

1. suite 不允许 regression 被选中。
2. APIClient 不允许写方法。

## 3. 动态测试数据

真实文件：

`automation/utils/data_generator.py`

### 3.1 用户数据

```python
@dataclass(frozen=True, slots=True)
class UserData:
    username: str
    password: str = field(repr=False)
```

`repr=False` 表示：

```text
打印对象时隐藏密码
```

生成用户名：

```python
username = f"{prefix}_{uuid4().hex[:12]}"
```

为什么加 UUID：

- 并行 worker 不撞用户名。
- 重复运行不撞历史数据。
- 测试失败后重跑不会 409。

密码用 Faker 生成，并检查长度。

### 3.2 订单数据

```python
@dataclass(frozen=True, slots=True)
class OrderData:
    title: str
    amount: float
    status: str
```

标题：

```text
auto-<uuid片段>-<faker单词>
```

金额：

```text
0.01 ~ 9999.99
```

状态：

```text
pending/paid/shipped/done/canceled
```

### 3.3 数据工厂不负责创建业务数据

`TestDataFactory` 只返回 Python 数据对象。

它不会：

- 注册用户。
- 创建订单。
- 删除数据。

创建和清理由 fixture 负责。这是单一职责。

## 4. fixture 数据生命周期

### 4.1 `auth_user`

```python
user = data_factory.user()
user_dict = {
    "username": user.username,
    "password": user.password,
}

try:
    yield user_dict
finally:
    db_client.delete_user_by_username(user.username)
    assert not db_client.user_exists(user.username)
```

生命周期：

```text
生成数据
→ 测试使用
→ 删除用户/session/order
→ 断言用户不存在
```

### 4.2 `created_order`

```python
response = order_service.create_order(
    title=order_data.title,
    amount=order_data.amount,
    status=order_data.status,
)
created = response.json()
order_id = created["id"]

try:
    yield order_data, created
finally:
    delete_response = order_service.delete_order(order_id)
    missing_response = order_service.get_order(order_id)
    assert missing_response.status_code == 404
```

设计思路：

```text
setup 创建真实订单
→ 测试只关注断言
→ teardown 删除并证明 404
```

## 5. `DBClient`

真实文件：

`automation/core/db_client.py`

能力：

```python
user_exists
session_exists
order_exists
delete_session
delete_user_by_username
```

为什么不只用 API 验证：

```text
API 成功响应可能仍需要确认持久化
测试清理需要直接校验残留
```

DBClient 使用 `sqlite3`，每次连接：

```python
connection.execute("PRAGMA foreign_keys = ON")
connection.execute("PRAGMA busy_timeout = ...")
```

`busy_timeout` 用于降低 SQLite 并发写锁失败概率。

## 6. token 管理

真实文件：

`automation/services/token_manager.py`

### 6.1 为什么需要缓存

每个测试如果重复登录：

- 增加请求数。
- 增加耗时。
- 增加 session 数据。

TokenManager：

```text
第一次获取
→ login
→ 缓存 token

第二次获取
→ validator 检查
→ 有效则直接返回
```

### 6.2 失效刷新

```python
def get_valid_token(self, *, force_refresh=False) -> str:
    if (
        not force_refresh
        and self._token is not None
        and self.validator(self._token)
    ):
        return self._token

    return self.refresh()
```

刷新：

```text
重新登录
→ 替换 token
→ login_count += 1
```

### 6.3 两类 token 不要混淆

`test_trace` 中的局部变量：

```python
reset_token = start_trace_context(
    traffic_tag=settings.traffic_tag,
)
```

`reset_token` 是 ContextVar 的恢复令牌。

认证 fixture：

```python
def token(token_manager: TokenManager) -> str:
    return token_manager.get_valid_token()
```

是 Bearer token 字符串。

二者完全不同。

## 7. trace 与请求历史

### 7.1 trace

文件：

`automation/core/trace_context.py`

每条测试：

```text
生成 trace_id
→ API/浏览器加入请求头
→ 日志显示 trace
→ 请求历史记录 trace
→ 失败附件记录 trace
```

相关 API：

```python
start_trace_context
stop_trace_context
get_trace_context
get_trace_id
```

`stop_trace_context(reset_token)` 恢复 ContextVar，不删除认证 token。

### 7.2 请求历史

文件：

`automation/core/request_context.py`

`record_request_exchange()` 保存：

```text
request method/url/params/headers/body
response status/headers/body/elapsed_ms
```

写入前调用 `redact_data()`，避免 token、密码和 Cookie 明文进入报告。

### 7.3 异常层次设计

文件：

`automation/core/exceptions.py`

```python
class AutomationError(Exception):
    pass


class APIClientError(AutomationError):
    pass


class APITransportError(APIClientError):
    pass


class APIResponseError(APIClientError):
    pass


class ReadOnlyViolationError(APIClientError):
    pass


class CircuitOpenError(APIClientError):
    pass
```

实际类还保存 `method`、`url`、`status_code`、`cause` 等上下文。

设计思路：

```text
AutomationError
├── APIClientError
│   ├── APITransportError
│   ├── APIResponseError
│   ├── ReadOnlyViolationError
│   └── CircuitOpenError
```

这样调用方可以按异常含义处理，而不是只比较错误文本。

### 7.4 日志与脱敏

文件：

`automation/core/logger.py`

敏感字段集合：

```python
_SENSITIVE_KEYS = frozenset({
    "authorization",
    "cookie",
    "set-cookie",
    "token",
    "access_token",
    "refresh_token",
    "password",
    "api_key",
    "x-api-key",
})
```

递归脱敏：

```python
def redact_data(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {
            key: (
                REDACTED_VALUE
                if str(key).lower() in _SENSITIVE_KEYS
                else redact_data(item)
            )
            for key, item in value.items()
        }
    if isinstance(value, list):
        return [redact_data(item) for item in value]
    if isinstance(value, tuple):
        return tuple(redact_data(item) for item in value)
    return value
```

日志过滤器：

```python
class TraceIdFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        record.trace_id = get_trace_id() or "-"
        return True
```

设计思路：

```text
业务代码正常 logger.info
→ 过滤器自动附带 trace_id
→ formatter 自动输出
```

### 7.5 请求限流与熔断

文件：

`automation/core/request_guard.py`

限流核心：

```python
def wait(self) -> None:
    if self.minimum_interval_seconds == 0:
        return

    with self._lock:
        now = self._clock()
        delay = max(0.0, self._next_allowed_at - now)
        if delay > 0:
            self._sleeper(delay)
        now = self._clock()
        self._next_allowed_at = (
            max(now, self._next_allowed_at)
            + self.minimum_interval_seconds
        )
```

熔断状态：

```text
closed     正常
open       拒绝请求
half_open  恢复窗口后探测
```

关键原则：

```text
只有 httpx 传输失败才计为失败
HTTP 4xx/5xx 表示服务器已经返回响应
```

### 7.6 Allure 附件

文件：

`automation/core/allure_utils.py`

```python
def attach_redacted_json(name: str, data: Any) -> None:
    allure.attach(
        body=format_log_data(data),
        name=name,
        attachment_type=AttachmentType.JSON,
    )
```

`format_log_data()` 先脱敏再序列化，因此请求头中的 Authorization、密码和 token 不会明文进入 Allure。

截图：

```python
def attach_screenshot(path: str | Path, *, name="失败截图") -> None:
    allure.attach.file(
        str(path),
        name=name,
        attachment_type=AttachmentType.PNG,
    )
```

### 7.7 YAML 数据加载

文件：

`automation/core/yaml_loader.py`

输入要求：

```text
顶层必须是数组
每条必须是对象
每条必须有非空唯一 id
```

核心校验：

```python
case_id = case.get("id")
if not isinstance(case_id, str) or not case_id.strip():
    raise ValueError("测试数据缺少 id")
if normalized_id in seen_ids:
    raise ValueError("测试数据存在重复 id")
```

设计思路：

```text
先验证数据结构
→ 再交给 pytest 参数化
```

这样可以避免重复用例 ID 和难以定位的隐式数据错误。

### 7.8 浏览器生命周期

文件：

`automation/core/web_driver.py`

```python
class BrowserManager:
    def start(self) -> None:
        playwright = sync_playwright().start()
        browser = playwright.chromium.launch(
            headless=self.headless,
            slow_mo=self.slow_mo,
        )

    def new_context(self, *, base_url, ignore_https_errors=False):
        return self.browser.new_context(
            base_url=base_url,
            ignore_https_errors=ignore_https_errors,
        )

    def close(self) -> None:
        self.browser.close()
        self.playwright.stop()
```

实际代码还保存对象、处理异常幂等和支持上下文管理器。

设计思路：

```text
session：一个 Chromium
function：每条测试一个 BrowserContext
function：每条测试一个 Page
```

### 7.9 `core/__init__.py`

它是公共导出门面。

测试可以写：

```python
from core import APIClient, DBClient, validate_json_contract
```

而不需要知道每个类具体在哪个文件。

门面不应包含业务逻辑。它只负责汇总导出。

## 8. JSON Schema

校验模块：

`automation/core/schema_validator.py`

真实 schema：

- `testdata/schemas/order.json`
- `testdata/schemas/order_list.json`
- `testdata/schemas/auth_response.json`

`order.json` 要求：

```text
id
title
amount
status
created_at
```

并设置：

```json
"additionalProperties": false
```

这表示只要多出字段，契约测试也失败。

设计目标：

```text
保证接口响应结构可预测
提前发现字段删除、改名和类型变化
```

## 9. Allure 和失败分类

APIClient 自动添加：

```text
HTTP GET /api/orders step
请求上下文附件
响应上下文附件
```

失败 hook：

```text
失败分类
UI 截图
请求历史
trace_id
```

分类：

| 分类 | 典型原因 |
|---|---|
| `environment` | 网络、熔断、超时 |
| `configuration` | 只读、环境配置错误 |
| `product_assertion` | 产品行为或测试期望不一致 |
| `framework_or_test` | 框架或测试代码错误 |
| `unknown` | 需人工归类 |

`AssertionError` 不能直接认定为产品缺陷，所以要人工对比需求和测试期望。

## 10. flaky 管理

### 10.1 重试不等于 flaky 登记

```python
pytest.mark.flaky(
    reruns=2,
    reruns_delay=1,
    only_rerun=["APITransportError"],
)
```

含义：

```text
允许环境传输失败重试
```

不是：

```text
承认这条测试永远不稳定
```

### 10.2 known_flaky

```python
@pytest.mark.known_flaky(
    issue="ISSUE-123",
    owner="qa-team",
    expires="2026-12-31",
    reason="等待异步索引修复",
)
```

必须包含：

```text
issue
owner
expires
reason
```

过期后 collection 失败。

### 10.3 Ledger

`FlakyAttemptLedger` 记录：

```text
nodeid
outcome
when
classification
known_flaky
```

先失败重试后通过：

```text
status = flaky
```

最终失败：

```text
status = failed
```

## 11. 阶段 3 练习

### 练习 1：解释数据生命周期

画出一条测试从生成用户到删除用户的过程：

```text
data_factory.user
→ auth_user
→ token_manager
→ API 注册
→ DB session
→ auth_user teardown
→ DB 删除
```

### 练习 2：检查数据库

运行：

```powershell
uv run pytest tests/api/test_db_client.py -v --env=dev
```

解释为什么数据库检查是 API 断言之外的额外验证。

### 练习 3：制造字段契约失败

在不提交的前提下，临时修改测试中的响应字段类型，运行契约测试，观察：

```text
哪个字段路径失败
错误 message
Allure 分类
```

验证后恢复。

### 练习 4：查看 trace

```powershell
uv run pytest tests/api/test_token_manager.py -v -s --env=dev
```

观察同一测试的日志 trace 是否一致。

## 12. 阶段 3 验收

- [ ] 能解释 YAML 和环境变量优先级。
- [ ] 能解释 dev/staging/prod 策略。
- [ ] 能解释动态数据为什么需要 UUID。
- [ ] 能解释 auth_user 和 created_order 的 teardown。
- [ ] 能解释 DBClient 的作用。
- [ ] 能区分 trace reset token 和 Bearer token。
- [ ] 能解释 trace_id 从测试到请求和日志的传递。
- [ ] 能解释 JSON Schema 的作用。
- [ ] 能解释 `flaky` 和 `known_flaky` 的差异。
- [ ] 能从 Allure 查看请求、响应、截图和 trace。

# 阶段 4：并行、串行、三通道和 Docker

## 1. 阶段目标

学完后应能：

- 理解 xdist 并行。
- 理解 serial marker。
- 解释 90 + 2 + 1。
- 理解 smoke、regression 和 serial 的分流。
- 理解 Docker image、container、volume 和 Compose。
- 本地执行三通道。
- 知道何时需要重新构建镜像。

## 2. 并行是什么

普通执行：

```text
测试 A
→ 测试 B
→ 测试 C
```

并行：

```text
worker 1：测试 A
worker 2：测试 C

worker 1：测试 B
worker 2：测试 D
```

命令：

```powershell
uv run pytest -n 2 --env=dev
```

好处：

```text
缩短 API、单元测试和非关键 UI 测试时间
```

风险：

- 用户名重复。
- 订单标题重复。
- SQLite 写锁竞争。
- UI 页面状态冲突。
- session 资源竞争。

本项目通过：

- UUID 动态数据。
- 独立 auth_user。
- DBClient 清理。
- serial 分流。

降低风险。

## 3. serial 是什么

一个测试如果依赖稳定浏览器/数据状态：

```python
pytestmark = [
    pytest.mark.regression,
    pytest.mark.serial,
]
```

三通道中的 serial 通道：

```powershell
uv run pytest -m serial -q --env=dev
```

当前包含：

1. 订单 UI CRUD。
2. 混合 E2E。

## 4. 为什么有三通道

全量测试：

```text
93 项
```

如果全部并行：

- 关键 UI/E2E 可能互相干扰。

如果全部串行：

- 执行时间长。

因此拆成三条互斥路线：

### 通道 1：parallel

```powershell
uv run pytest `
    -m "regression and not serial" `
    -n 2 `
    --env=dev
```

含义：

```text
是 regression
且不是 serial
用两个 worker
```

当前预期 90 项。

### 通道 2：serial

```powershell
uv run pytest -m serial -q --env=dev
```

当前预期 2 项。

### 通道 3：smoke-only

```powershell
uv run pytest `
    -m "smoke and not regression" `
    --env=dev
```

当前预期 1 项。

### 总数

```text
90 + 2 + 1 = 93
```

为什么要加 `and not regression`：

有些测试同时属于：

```python
pytest.mark.smoke
pytest.mark.regression
```

它们已经在 parallel 通道中运行。smoke-only 通道排除 regression，避免重复执行。

## 5. Docker 基本概念

### 5.1 Image

镜像是一个已装好运行环境的模板。

本项目：

```text
app 镜像
→ Python + FastAPI 依赖

automation 镜像
→ Python + uv + pytest + Playwright + Chromium
```

### 5.2 Container

容器是镜像运行后的实例。

```text
app 容器
→ 运行订单系统

automation 容器
→ 执行 pytest
```

### 5.3 Compose

`docker-compose.yml` 是多个容器的启动编排：

```text
构建镜像
→ 启动 app
→ 等待 healthcheck
→ 启动 automation
→ 执行三通道
```

## 6. Compose 关键设计

### 6.1 静态网络和固定 IP

Chromium 访问 Docker 服务名时曾触发 HTTPS 升级。

项目改为：

```text
http://172.30.0.10:8000
```

因此 Compose 使用固定 subnet 和 app IP。

### 6.2 Volume

报告映射：

```text
容器 /workspace/reports
→ 宿主机 automation/reports
```

截图：

```text
容器 /workspace/screenshots
→ 宿主机 automation/screenshots
```

数据库：

```text
app-data volume
→ app 和 automation 共享
```

### 6.3 Healthcheck

automation 依赖 app 健康：

```yaml
depends_on:
  app:
    condition: service_healthy
```

避免测试先启动、app 后启动。

## 7. Docker 命令

构建：

```powershell
cd E:\python-pytest-ci-cd-ui-api
docker compose build
```

三通道：

```powershell
docker compose up --build `
  --abort-on-container-exit `
  --exit-code-from automation
```

日志：

```powershell
docker compose logs --no-color app
docker compose logs --no-color automation
```

停止：

```powershell
docker compose down
```

不要未经确认执行：

```powershell
docker compose down -v
```

## 8. 何时需要重新构建

需要：

- 修改 Dockerfile。
- 修改 pyproject/uv.lock。
- 修改 Playwright 安装。
- 修改 app 镜像依赖。
- 修改基础启动方式。

通常不需要：

- 修改普通测试代码。
- 修改 page object。
- 修改业务配置 YAML。

具体取决于 Compose 是否复制还是挂载对应文件。当前 automation 业务代码在镜像中，因此修改代码后执行 `--build` 是稳妥做法。

## 9. 阶段 4 练习

### 练习 1

运行：

```powershell
uv run pytest -m serial -v --env=dev
```

回答为什么只有 2 项。

### 练习 2

运行：

```powershell
uv run pytest `
  -m "regression and not serial" `
  -n 2 `
  -q `
  --env=dev
```

观察 worker 并行日志。

### 练习 3

解释：

```text
90 + 2 + 1 = 93
```

每一项分别来自什么 marker 组合。

### 练习 4

运行 Compose 三通道并找到：

- 三份 HTML。
- `docker-allure`。
- 三份 flaky JSON。

## 10. 阶段 4 验收

- [ ] 能解释 `-n 2`。
- [ ] 能解释 function fixture 在 worker 内隔离。
- [ ] 能解释 serial marker。
- [ ] 能解释 smoke-only 为什么排除 regression。
- [ ] 能算出 90 + 2 + 1。
- [ ] 能区分 image、container、volume、Compose。
- [ ] 能运行 Docker 三通道。
- [ ] 能说明为何使用固定 IP。
- [ ] 能说明报告如何从容器回到宿主机。

# 阶段 5：GitHub Actions 与长期维护

## 1. 阶段目标

学完后应能：

- 理解 GitHub Actions 的基本组成。
- 看懂 `.github/workflows/ci.yml`。
- 理解 job、step、runner、artifact、secret 和 Pages。
- 查看 CI 失败并定位到正确通道。
- 理解 flaky analytics 和 history cache。
- 完成日常依赖、测试、文档和 flaky 维护。

## 2. GitHub Actions 是什么

本地：

```text
开发者电脑
→ 启动 Docker
→ 执行 pytest
→ 查看报告
```

GitHub Actions：

```text
GitHub 云端 runner
→ 检出代码
→ 安装工具
→ 构建 Docker
→ 启动 app
→ 执行三通道
→ 上传报告
→ 发布 Allure
```

它解决：

- 每次提交自动执行测试。
- 不依赖某台开发者电脑。
- 报告统一保存。
- 失败可阻断合并或触发通知。

## 3. 基本术语

| 术语 | 本项目含义 |
|---|---|
| Workflow | 整个自动化流水线 |
| Job | 一组步骤，例如测试 job、Allure 发布 job |
| Step | 单个操作，例如 checkout、docker build |
| Runner | 执行 job 的云端机器 |
| Artifact | 测试产生的报告、日志、截图 |
| Secret | Slack webhook 等敏感配置 |
| Cache | 保存跨运行历史，例如 analytics history |
| GitHub Pages | 部署静态 Allure 的网站 |

## 4. 触发条件

当前 workflow：

```yaml
on:
  push:
    branches:
      - master
      - main
  pull_request:
  workflow_dispatch:
```

含义：

- push 到主分支。
- 创建或更新 pull request。
- 在 Actions 页面手工运行。

## 5. 测试 Job 的执行顺序

```text
checkout
→ 显示 Docker 版本
→ 安装 Ruff
→ Ruff + git diff --check
→ docker compose config
→ 准备 reports/screenshots
→ 恢复 analytics history
→ 构建镜像
→ 启动 app
→ 运行三通道
→ 生成失败聚类
→ 保存 analytics history
→ 收集 Docker 日志
→ 上传 artifact
→ 写 Job Summary
→ 追加 analytics summary
→ 失败通知
→ 停止容器
```

为什么要先执行静态检查：

```text
如果 Ruff 或 Compose 配置已失败
没有必要花时间构建和运行完整测试
```

## 6. 为什么 app 先启动

```yaml
docker compose up -d --wait app
```

`-d`：

```text
后台运行
```

`--wait`：

```text
等待 healthcheck 通过
```

然后：

```yaml
docker compose run --rm automation
```

执行 automation 服务命令。

## 7. Artifact

上传路径：

```text
automation/reports/
automation/screenshots/
```

典型内容：

```text
report-parallel.html
report-serial.html
report-smoke.html
docker-allure/
flaky-parallel.json
flaky-serial.json
flaky-smoke.json
analytics/dashboard.json
analytics/history.json
analytics/summary.md
docker-compose.log
screenshots/
```

Artifact 和 Git 的区别：

```text
Artifact 是每次运行产生的结果
通常不提交 Git
```

## 8. Allure Pages

`publish-allure` job 会：

1. 下载 artifact。
2. 找到 `docker-allure`。
3. 安装 Java 和 Allure CLI。
4. 恢复历史趋势。
5. 生成静态 HTML。
6. 保存历史。
7. 部署到 GitHub Pages。

Pages 优点：

```text
每次 push 后固定访问地址
无需下载 artifact
无需本地 allure serve
```

## 9. Analytics 和趋势

测试 job 运行：

```text
uv run python report_analytics.py
```

合并三通道 flaky：

```text
flaky-parallel
flaky-serial
flaky-smoke
```

输出：

```text
dashboard.json
history.json
summary.md
```

`history.json` 通过 Actions cache 跨运行恢复。

第二轮 workflow 应能看到上一轮趋势。

## 10. Secret

Slack webhook：

```yaml
env:
  SLACK_WEBHOOK_URL: ${{ secrets.SLACK_WEBHOOK_URL }}
```

Secret 不应：

- 写进 YAML 明文。
- 写进测试代码。
- 打印到日志。
- 提交到 Git。

## 11. CI 失败怎么看

先确认失败步骤：

### Ruff 失败

```text
修格式、导入、未使用变量或类型规则
```

### Compose config 失败

```text
本地运行 docker compose config
检查 YAML 缩进、环境变量和 service
```

### Docker build 失败

```text
检查 Dockerfile、依赖锁、COPY 路径、网络
```

### app healthcheck 失败

```text
查看 docker compose logs app
检查端口、启动异常和 SQLite
```

### tests 失败

确认是哪条通道：

```text
parallel
serial
smoke
```

下载 artifact，查看：

```text
HTML
Allure
flaky JSON
Docker 日志
截图
```

### analytics 失败

检查：

- flaky 文件是否存在。
- JSON 格式是否合法。
- report_analytics.py 是否正常。
- history cache 是否损坏。

### Pages 失败

检查：

- artifact 中是否有 docker-allure。
- Java/Allure 安装。
- Pages 权限。
- deploy-pages 日志。

## 12. 阶段 5 练习

### 练习 1

在 GitHub Actions 页面找到：

```text
Automation Tests
```

记录：

- workflow 名称。
- job 名称。
- 三通道结果。
- artifact 名称。
- Pages URL。

### 练习 2

下载 artifact，确认包含：

- 三份 HTML。
- Allure 结果。
- flaky JSON。
- analytics。

### 练习 3

连续手工运行两次 workflow，确认：

- 第一次创建趋势历史。
- 第二次恢复历史并显示至少两条趋势。

### 练习 4

用一句话解释：

```text
为什么 GitHub Actions 不是测试框架本身？
```

参考答案：

> GitHub Actions 是外部执行和编排平台，真正执行测试的是 Docker 中的 pytest 和 automation 框架。

## 13. 阶段 5 验收

- [ ] 能解释 workflow/job/step/runner。
- [ ] 能看懂 CI 测试 job 的主要步骤。
- [ ] 能定位三通道失败。
- [ ] 能找到 artifact。
- [ ] 能使用 Allure Pages。
- [ ] 能解释 secret。
- [ ] 能解释 analytics history。
- [ ] 能判断 CI 失败落在 Ruff、Compose、build、app、tests、analytics 或 Pages。

# 第 6 章：五阶段串成完整能力

## 1. 从需求到测试

新需求：

```text
订单列表支持按标题搜索
```

分析：

```text
API：
GET /api/orders?q=关键字

UI：
输入搜索框并点击搜索

数据：
至少创建两条标题不同的订单

断言：
只有匹配关键字的结果出现
```

落地：

```text
HTTP 细节 → OrderService.list_orders
UI 操作 → OrderPage.search
数据 → order_data 或 TestDataFactory
数据库验证 → DBClient
契约 → order_list.json
报告 → Allure 和失败 hook
CI → regression 通道
```

## 2. 从失败到根因

失败：

```text
test_ui_order_journey... 失败
```

排查：

```text
1. 看 trace_id
2. 看失败分类
3. 看失败阶段 setup/call/teardown
4. 看 Allure 请求/响应
5. 看 UI 截图
6. 看 test data
7. 看 app 日志
8. 判断是环境、产品、配置还是框架
```

不要把“重跑通过”当根因结论。

## 3. 从维护到扩展

新增接口：

```text
service 方法
→ fixture，如果需要
→ API 测试
→ schema，如果响应复杂
→ regression marker
→ 运行专项和全量
```

新增页面：

```text
page object
→ 继承 BasePage
→ data-testid
→ 显式等待
→ UI 测试
```

## 4. 真正理解的判断标准

能不看代码回答：

1. pytest 如何发现测试？
2. fixture 在测试前做了什么？
3. 为什么 `order_service` 会间接触发用户注册和登录？
4. APIClient 请求前有哪些检查？
5. UI 请求为什么不经过 APIClient？
6. 4xx 和网络异常有什么区别？
7. trace_id 如何进入 API 和浏览器请求？
8. 测试数据如何清理？
9. 为什么数据库还要校验？
10. 为什么存在 smoke/regression/serial？
11. 三通道为什么是 90 + 2 + 1？
12. Docker image 和 container 有什么区别？
13. Compose 为什么需要固定 IP？
14. artifact、Pages、cache 分别做什么？
15. known_flaky 为什么要过期？

## 5. 最终实践任务

完成以下任务后，才算具备独立上手能力。

### 任务 A：API

新增一条订单查询测试：

- 用动态数据创建订单。
- 查询详情。
- 验证字段。
- 使用 `created_order` 自动清理。
- 运行专项和完整回归。

### 任务 B：UI

新增一条 UI 登录失败测试：

- 使用已注册用户。
- 故意输入错误密码。
- 等待错误提示。
- 不直接写 locator。

### 任务 C：契约

为订单列表增加一个 schema 字段约束，验证正例和字段类型错误反例。

### 任务 D：调试

使用 VS Code 断点追踪：

```text
test
→ OrderService.list_orders
→ APIClient.request
→ 返回 Response
```

### 任务 E：Docker

执行三通道并解释：

```text
90 + 2 + 1 = 93
```

### 任务 F：CI

推送一次变化，查看：

- Actions 是否通过。
- artifact。
- Pages Allure。
- analytics。

# 附录 A：核心术语表

| 术语 | 最简单解释 |
|---|---|
| pytest | 执行测试的框架 |
| fixture | 测试前准备、测试后清理的资源 |
| marker | 测试标签 |
| service | 业务接口封装 |
| page object | 页面定位和动作封装 |
| APIClient | 统一 HTTP 入口 |
| hook | pytest 生命周期事件函数 |
| trace_id | 关联一次测试日志和请求的 ID |
| Schema | 接口响应结构规则 |
| smoke | 最小快速检查 |
| regression | 更完整的回归 |
| serial | 必须串行运行 |
| xdist | pytest 并行插件 |
| worker | xdist 启动的独立执行进程 |
| flaky | 重试后通过或不稳定的测试 |
| known_flaky | 带 issue/owner/期限的已知不稳定债务 |
| Allure | 可视化测试报告 |
| artifact | CI 产物文件 |
| image | Docker 环境模板 |
| container | 运行中的镜像实例 |
| volume | 容器和宿主共享的数据目录 |
| Compose | 多个容器的启动编排 |
| runner | GitHub Actions 执行机器 |

# 附录 B：常用命令速查

```powershell
# 本地环境
cd E:\python-pytest-ci-cd-ui-api
.\start.ps1

cd automation
uv sync --frozen
uv lock --check

# 全量
uv run pytest -v --env=dev

# API
uv run pytest tests/api -v --env=dev

# UI
uv run pytest tests/ui -v --env=dev

# E2E
uv run pytest tests/e2e/test_user_journey.py -v --env=dev

# 单测试
uv run pytest `
  tests/api/test_auth.py::test_login_returns_token `
  -v --env=dev

# marker
uv run pytest -m smoke -v --env=dev
uv run pytest -m regression -v --env=dev
uv run pytest -m serial -v --env=dev

# 参数
uv run pytest -k "order and not ui" -v --env=dev

# 首个失败停止
uv run pytest -x -v --env=dev

# fixture 生命周期
uv run pytest `
  tests/e2e/test_user_journey.py `
  -vv -s --setup-show --env=dev

# 并行
uv run pytest `
  -m "regression and not serial" `
  -n 2 -v --env=dev

# 三通道
cd E:\python-pytest-ci-cd-ui-api
docker compose up --build `
  --abort-on-container-exit `
  --exit-code-from automation

# 停止容器
docker compose down

# 静态检查
ruff check .
git diff --check

# analytics
cd automation
uv run python report_analytics.py `
  --report-file reports/flaky-summary.json `
  --history reports/analytics/history.json `
  --output reports/analytics/dashboard.json `
  --summary-md reports/analytics/summary.md `
  --run-id local `
  --commit local `
  --branch local
```

# 附录 C：故障速查

| 现象 | 优先检查 |
|---|---|
| `unrecognized arguments: --env` | 是否用 `uv run pytest`，是否加载 conftest |
| `venv\Scripts\python.exe` 不存在 | 重建根目录 `venv` |
| Playwright 浏览器缺失 | `uv run playwright install chromium` |
| `APITransportError` | app、网络、代理、Docker |
| `CircuitOpenError` | 服务是否持续不可达 |
| `ReadOnlyViolationError` | 当前环境是否 prod 或 read_only |
| 401 | token/session 是否有效 |
| 404 | 资源 ID、用户隔离、数据是否已删除 |
| 422 | 请求字段和 FastAPI 模型 |
| Schema 失败 | 字段名称、类型、额外字段 |
| UI locator 失败 | data-testid、页面加载、截图 |
| 数据库锁 | 并发写、连接、busy timeout |
| fixture teardown 失败 | 删除接口、DB 残留、用户隔离 |
| CI artifact 无报告 | pytest 是否生成、路径是否正确 |
| Allure Pages 失败 | docker-allure、Java、Pages 权限 |

# 附录 D：建议学习记录模板

每个新知识点记录：

```text
主题：
对应文件：
它解决的问题：
输入：
输出：
调用方：
被调用方：
正常路径：
失败路径：
我可以复现的命令：
出现问题时看什么报告：
我仍然不懂的问题：
```

# 附录 E：课程完成检查表

## 阶段 1

- [ ] pytest 发现规则
- [ ] assert
- [ ] fixture
- [ ] scope
- [ ] marker
- [ ] 参数化
- [ ] 本地命令

## 阶段 2

- [ ] AuthService
- [ ] OrderService
- [ ] APIClient 主链
- [ ] BasePage
- [ ] LoginPage
- [ ] OrderPage
- [ ] API 测试
- [ ] UI 测试
- [ ] 混合 E2E

## 阶段 3

- [ ] Settings
- [ ] 环境变量
- [ ] execution profile
- [ ] TestDataFactory
- [ ] DBClient
- [ ] token manager
- [ ] trace
- [ ] 请求历史
- [ ] JSON Schema
- [ ] Allure
- [ ] flaky

## 阶段 4

- [ ] xdist
- [ ] serial
- [ ] smoke-only
- [ ] 三通道
- [ ] Docker image
- [ ] Docker container
- [ ] volume
- [ ] Compose

## 阶段 5

- [ ] workflow
- [ ] job
- [ ] step
- [ ] artifact
- [ ] Pages
- [ ] secret
- [ ] analytics history
- [ ] CI 故障定位

# 附录 F：当前实现边界与不猜测原则

本手册依据 2026-11-26 当前仓库代码编写。

以下事实已经通过代码和运行配置确认：

- 自动化项目位于 `automation/`。
- pytest 本地完整基线为 93 个测试项。
- Docker 三通道为 90 + 2 + 1。
- dev 默认 full，允许写。
- staging 默认 regression，允许写。
- prod 默认 smoke，只允许 smoke。
- prod 当前使用 `prod.example.invalid` 占位域名。
- prod 当前 `read_only=true`。
- API 与浏览器请求都会注入 trace 和 traffic tag。
- 熔断只统计 HTTP 传输失败。
- flaky JSON、analytics history 和 Allure Pages 已接入。

不能从当前项目推断：

- 真实生产系统已经接入。
- 真实生产账号或 secret 已配置好。
- 其他产品可以直接复用当前订单业务 service/page。
- 当前客户端熔断是跨机器、跨 worker 的全局熔断。
- 当前 analytics 是完整 Web 监控平台。
- 其他数据库可以直接复用当前 SQLite `DBClient`。

遇到未确认内容时，应检查：

1. 实际代码。
2. `config` 配置。
3. pytest 收集结果。
4. Docker Compose 实际输出。
5. GitHub Actions 当前运行结果。

不能只根据概念或习惯猜测。

# 结语

学习这个框架最重要的不是背代码，而是保持一条稳定思路：

```text
先看测试业务步骤
→ 找对应 fixture
→ 找 service/page object
→ 找 core 行为
→ 看被测系统响应
→ 看报告和 trace
→ 看 teardown 是否清理完整
```

当一个失败出现时，先问：

1. 测试想做什么？
2. 哪一层真正失败？
3. 有没有 trace、请求响应和截图？
4. 失败分类是什么？
5. 是环境、产品、配置还是框架？
6. 数据是否残留？

能按这六步独立排查，就说明已经不再只是“会运行测试”，而是真正开始掌握自动化框架。

