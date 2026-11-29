# 自动化测试框架完整使用手册

## 文档信息

- 目标读者：从未编写过自动化测试的手工测试人员
- 目标：读完本手册后，能够启动环境、编写 API/UI/E2E 用例、定位失败、维护配置、更新页面对象和扩展框架
- 项目路径：`E:\python-pytest-ci-cd-ui-api`
- 自动化目录：`automation/`
- 命令默认规则：
  - 被测系统命令在项目根目录执行。
  - pytest 与报告分析命令在 `automation/` 执行。
  - Docker Compose 命令在项目根目录执行。

相关文档：

- [框架结构关系图](framework-architecture.md)
- [全部模块详细说明](framework-modules.md)
- [日常运行手册](runbook.md)
- [团队协作规范](collaboration.md)

## 1. 学习自动化前必须理解的概念

### 1.1 手工测试与自动化的对应关系

手工测试：

```text
打开浏览器
→ 输入账号密码
→ 点击登录
→ 新增订单
→ 查看列表
→ 断言结果
```

自动化测试：

```text
pytest 发现测试函数
→ fixture 准备用户和页面
→ page object 操作浏览器
→ expect/assert 检查结果
→ teardown 清理数据
```

手工测试的步骤没有消失，而是变成了可重复执行的代码。

### 1.2 pytest

pytest 是测试执行器：

- 找文件名以 `test_` 开头的测试。
- 找函数名以 `test_` 开头的用例。
- 根据函数参数准备 fixture。
- 记录通过、失败和跳过。
- 生成报告。

### 1.3 fixture

fixture 是测试开始前准备好、测试结束后清理的对象。

例如：

```python
def test_example(token: str) -> None:
    assert token
```

测试函数不需要自己登录，pytest 会找到名为 `token` 的 fixture。

### 1.4 service

service 封装业务接口。

不要这样写：

```python
httpx.get("http://127.0.0.1:8000/api/orders")
```

应使用：

```python
order_service.list_orders()
```

路径、鉴权和请求参数都集中在 service 中。

### 1.5 page object

page object 封装页面定位和操作。

不要这样写：

```python
page.locator("#order-title").fill("abc")
```

应使用：

```python
order_page.create_order(
    title="abc",
    amount=10,
    status="pending",
)
```

### 1.6 断言

断言是自动化测试判断“实际结果是否符合预期”的地方。

常见断言：

```python
assert response.status_code == 200
assert body["title"] == expected_title
expect(locator).to_be_visible()
```

没有断言的代码通常只是操作，不是测试。

## 2. 第一次运行项目

### 2.1 检查目录

```powershell
cd E:\python-pytest-ci-cd-ui-api
Get-ChildItem
```

应看到：

```text
app/
automation/
docs/
venv/
```

### 2.2 检查被测系统依赖

```powershell
.\venv\Scripts\python.exe -c "import fastapi, uvicorn, httpx; print('app deps ok')"
```

预期：

```text
app deps ok
```

如果 `venv` 不存在：

```powershell
uv venv venv --python 3.11
uv pip install --python venv\Scripts\python.exe -r requirements-dev.lock
```

### 2.3 启动被测系统

```powershell
.\start.ps1
```

预期：

```text
Uvicorn running on http://127.0.0.1:8000
Application startup complete.
```

浏览器检查：

```text
http://127.0.0.1:8000
http://127.0.0.1:8000/docs
```

### 2.4 检查自动化依赖

另开 PowerShell：

```powershell
cd E:\python-pytest-ci-cd-ui-api\automation
uv sync --frozen
uv run playwright install chromium
uv lock --check
```

### 2.5 运行首个 E2E

```powershell
uv run pytest tests/e2e/test_user_journey.py -v --env=dev
```

预期：

```text
1 passed
```

### 2.6 运行完整回归

```powershell
uv run pytest -v --env=dev
```

当前基线：

```text
93 passed
```

## 3. 测试代码如何被发现

### 3.1 文件命名

必须是：

```text
test_*.py
```

例如：

```text
tests/api/test_customer.py
tests/ui/test_login_ui.py
```

### 3.2 函数命名

必须是：

```text
test_*
```

例如：

```python
def test_login_with_valid_password() -> None:
    assert "valid-password".startswith("valid")
```

### 3.3 marker

```python
pytestmark = pytest.mark.regression
```

按模块标记所有测试。

单个函数也可以：

```python
@pytest.mark.serial
def test_critical_order_flow(token: str) -> None:
    assert token
```

### 3.4 fixture 注入

```python
def test_example(order_data: OrderData) -> None:
    assert order_data.title
```

pytest 按参数名查找 fixture，不使用普通函数调用。

## 4. 从手工用例变成 API 自动化

假设手工用例是：

```text
前置：已登录
步骤：查询刚创建的订单详情
预期：
1. 状态码 200
2. ID、标题、金额、状态正确
```

### 4.1 确定可复用 fixture

- 用户：`auth_user`
- 登录和 token：`order_service` 间接依赖 `token`
- 创建订单：`created_order`
- API 操作：`order_service`

### 4.2 创建测试文件

文件：

```text
automation/tests/api/test_order_detail_example.py
```

完整内容：

```python
"""新增示例：创建订单后查询详情。"""

from typing import Any

import allure
import pytest

from services import OrderService
from utils import OrderData

pytestmark = [
    pytest.mark.regression,
    pytest.mark.flaky(
        reruns=2,
        reruns_delay=1,
        only_rerun=["APITransportError"],
    ),
]


@allure.feature("订单 API")
@allure.story("订单详情")
def test_created_order_can_be_retrieved(
    created_order: tuple[OrderData, dict[str, Any]],
    order_service: OrderService,
) -> None:
    """API 创建订单后应能查询到相同的订单详情。"""
    expected, created = created_order

    response = order_service.get_order(created["id"])

    assert response.status_code == 200, response.text

    body = response.json()
    assert body["id"] == created["id"]
    assert body["title"] == expected.title
    assert body["amount"] == pytest.approx(expected.amount)
    assert body["status"] == expected.status
```

### 4.3 运行专项

```powershell
cd E:\python-pytest-ci-cd-ui-api\automation
uv run pytest tests/api/test_order_detail_example.py -v --env=dev
```

### 4.4 为什么不需要手工删除

`created_order` fixture 的 teardown 会：

1. 调用删除接口。
2. 允许 204 或 404。
3. 再次查询详情。
4. 断言返回 404。

`auth_user` 最终删除用户及关联数据。

## 5. 从手工用例变成 UI 自动化

假设手工用例：

```text
前置：用户已注册
步骤：
1. 打开登录页
2. 输入账号密码
3. 登录
4. 新增订单
预期：订单出现在列表
```

### 5.1 确定 fixture

- `login_page`
- `order_page`
- `auth_user`
- `token`：用于确认用户已通过 API 注册
- `order_data`

### 5.2 创建测试文件

文件：

```text
automation/tests/ui/test_order_create_example.py
```

完整内容：

```python
"""新增示例：UI 创建订单。"""

import pytest

from pages import LoginPage, OrderPage
from utils import OrderData

pytestmark = pytest.mark.regression


def test_user_can_create_order_through_ui(
    login_page: LoginPage,
    order_page: OrderPage,
    auth_user: dict[str, str],
    order_data: OrderData,
    token: str,
) -> None:
    """已注册用户应能通过 UI 创建订单。"""
    assert token

    login_page.open()
    login_page.submit_credentials(
        username=auth_user["username"],
        password=auth_user["password"],
    )
    login_page.wait_until_logged_in(
        auth_user["username"],
    )

    order_page.wait_until_ready()
    order_page.create_order(
        title=order_data.title,
        amount=order_data.amount,
        status=order_data.status,
    )
```

### 5.3 为什么不写 locator

错误：

```python
page.locator("#order-title").fill(order_data.title)
```

正确：

```python
order_page.create_order(...)
```

定位、显式等待和页面状态变化都在 `OrderPage` 中集中维护。

### 5.4 为什么写 `assert token`

`token` fixture 会触发：

```text
auth_user
→ API 注册用户
→ token_manager
→ 获取 token
```

这确保 UI 登录前用户已经存在。

### 5.5 是否必须写 `serial`

如果用例会操作共享页面状态或关键订单闭环，应标记：

```python
pytestmark = [
    pytest.mark.regression,
    pytest.mark.serial,
]
```

简单页面加载测试通常可以走并行 UI 通道。

## 6. 如何编写混合 E2E

E2E 的目标不是把所有操作都塞在一起，而是验证关键旅程。

推荐结构：

```text
UI 做用户动作
→ API 验证后端事实
→ Schema 验证契约
→ DB 验证持久化
→ 清理
→ UI/API 验证删除
```

现有完整示例：

```text
tests/e2e/test_user_journey.py
```

写作检查：

- 只选一个核心用户旅程。
- 每层验证目的明确。
- 不在 E2E 中重复全部 API 参数验证。
- 必须有 fallback 清理。
- 必须标记 `serial`。

## 7. 新测试的编写模板

### 7.1 API 测试模板

```python
from typing import Any

import pytest

from services import OrderService
from utils import OrderData

pytestmark = [
    pytest.mark.regression,
    pytest.mark.flaky(
        reruns=2,
        reruns_delay=1,
        only_rerun=["APITransportError"],
    ),
]


def test_business_behavior(
    order_service: OrderService,
    order_data: OrderData,
) -> None:
    """描述业务行为。"""
    response = order_service.list_orders(
        query=order_data.title,
    )

    assert response.status_code == 200
```

### 7.2 UI 测试模板

```python
import pytest

from pages import LoginPage, OrderPage

pytestmark = pytest.mark.regression


def test_ui_business_behavior(
    login_page: LoginPage,
    order_page: OrderPage,
    auth_user: dict[str, str],
    token: str,
) -> None:
    """描述页面行为。"""
    assert token
    login_page.open()
    login_page.submit_credentials(
        username=auth_user["username"],
        password=auth_user["password"],
    )
    login_page.wait_until_logged_in(
        auth_user["username"],
    )
    order_page.wait_until_ready()
```

### 7.3 数据驱动模板

```python
from pathlib import Path

import pytest

from core import load_yaml_test_cases

DATA_FILE = Path(__file__).resolve().parents[2] / "testdata" / "orders.yaml"
CASES = load_yaml_test_cases(DATA_FILE)


@pytest.mark.parametrize(
    "case",
    CASES,
    ids=[case["id"] for case in CASES],
)
def test_data_driven_case(case: dict) -> None:
    assert case["id"]
```

## 8. 日常命令

### 8.1 单文件

```powershell
uv run pytest tests/api/test_order.py -v --env=dev
```

### 8.2 单个测试

```powershell
uv run pytest `
    tests/e2e/test_user_journey.py::test_ui_order_journey_is_visible_to_api_and_ui `
    -v `
    --env=dev
```

### 8.3 marker

```powershell
uv run pytest -m smoke -v --env=dev
uv run pytest -m regression -v --env=dev
uv run pytest -m serial -v --env=dev
```

### 8.4 名称筛选

```powershell
uv run pytest -k "order and not ui" -v --env=dev
```

### 8.5 首次失败停止

```powershell
uv run pytest -x -v --env=dev
```

### 8.6 并行

```powershell
uv run pytest -m "regression and not serial" -n 2 -v --env=dev
```

### 8.7 查看 fixture 生命周期

```powershell
uv run pytest `
    tests/e2e/test_user_journey.py `
    -vv `
    -s `
    --setup-show `
    --env=dev
```

## 9. 报告查看

### 9.1 HTML

```text
automation/reports/report.html
```

### 9.2 Allure 本地

```powershell
cd automation
allure serve reports/docker-allure
```

或指定新的结果目录：

```powershell
uv run pytest tests/api -v `
    --alluredir=reports/allure-api `
    --clean-alluredir

allure serve reports/allure-api
```

### 9.3 flaky 汇总

```powershell
Get-Content reports/flaky-summary.json -Raw |
    ConvertFrom-Json
```

### 9.4 analytics

```powershell
uv run python report_analytics.py `
    --report-file reports/flaky-summary.json `
    --history reports/analytics/history.json `
    --output reports/analytics/dashboard.json `
    --summary-md reports/analytics/summary.md `
    --run-id local `
    --commit local `
    --branch local
```

## 10. 测试失败如何排查

### 10.1 先看失败类型

| 现象 | 常见原因 | 先检查 |
|---|---|---|
| `APITransportError` | app 未启动、网络、代理 | 健康检查、Docker、日志 |
| `CircuitOpenError` | 连续传输失败 | 等恢复窗口，检查服务 |
| `ReadOnlyViolationError` | prod 或覆盖了 read_only | 环境和配置 |
| 状态码断言失败 | 产品变化或测试预期错误 | 请求响应、产品需求 |
| Schema 失败 | 字段变化或额外字段 | schema 与真实响应 |
| UI locator 失败 | 元素改名/页面未加载 | screenshot、DOM、data-testid |
| `NameError`/`TypeError` | 框架或测试代码错误 | 完整堆栈 |
| 数据清理失败 | 删除接口、用户隔离、DB 锁 | API 404、DB 记录、日志 |

### 10.2 使用 trace_id

从日志找：

```text
trace=<32位值>
```

或从 Allure 请求上下文找 `trace_id`，再用相同值搜索：

- pytest 日志。
- Allure 附件。
- app 日志。
- CI artifact。

### 10.3 查看数据库

执行测试：

```powershell
uv run pytest tests/api/test_db_client.py -v --env=dev
```

或在 Python 调试脚本中使用：

```python
from config import Settings
from core import DBClient

settings = Settings.from_yaml("config/dev.yaml")
db = DBClient(settings.database_path)
print(db.user_exists("username"))
```

不要直接在生产数据库执行删除。

## 11. 日常测试用例维护

### 11.1 产品字段或行为变化

步骤：

1. 阅读失败断言和响应。
2. 确认产品新行为是需求变更还是缺陷。
3. 需求确认后更新测试预期。
4. 若接口结构变化，更新 JSON Schema。
5. 若页面元素变化，更新 page object。
6. 运行专项测试。
7. 运行完整回归。

### 11.2 页面元素变化

只改 page object：

```python
ORDER_TITLE_INPUT = "order-title-input"
```

不要在所有 UI 测试里搜替换 locator。

### 11.3 API 路径或字段变化

优先改 service：

```python
ORDERS_PATH = "/api/orders"
```

如果响应结构变化，同时更新 schema 和契约测试。

### 11.4 新环境

1. 在 `config/` 增加 YAML。
2. 更新 `EnvironmentName`。
3. 更新 `pytest_addoption` choices。
4. 更新环境策略。
5. 更新配置接线测试。
6. 确认 read_only、限速和熔断值。

不能只新增 YAML 而不更新类型和策略。

## 12. 日常框架维护

### 12.1 更新依赖

```powershell
cd automation
uv lock --upgrade-package <package>
uv sync --frozen
uv run pytest -v --env=dev
ruff check .
```

Docker 和 CI 仍需复验。

### 12.2 新增 fixture

步骤：

1. 明确 setup。
2. 明确返回值。
3. 明确 teardown。
4. 选择 function/session scope。
5. 写类型注解。
6. 运行使用它的最小测试。
7. 验证资源关闭和数据清理。

### 12.3 新增 marker

1. 在 `pytest.ini` 注册。
2. 说明用途。
3. 在 suite 过滤和 CI 通道中决定是否需要处理。
4. 增加测试验证 marker 行为。

### 12.4 新增 API service

1. 新建 `services/<domain>_service.py`。
2. 注入 `APIClient`。
3. 集中保存路径。
4. 封装业务 payload。
5. 需要鉴权时集中构造 header。
6. 返回原始 `httpx.Response`。
7. 在 `services/__init__.py` 导出。
8. 在 conftest 增加 fixture（如果需要）。

### 12.5 新增 page object

1. 继承 `BasePage`。
2. 把 `data-testid` 定义为类常量或在方法内部统一使用。
3. 封装业务动作，不暴露散乱 locator。
4. 使用 `expect()` 等待状态。
5. 增加测试。

### 12.6 新增 JSON Schema

1. 在 `testdata/schemas` 增加 JSON。
2. 明确 `$schema`。
3. 设置 required。
4. 设置 additionalProperties。
5. 限制字段类型和枚举。
6. 在测试模块加载。
7. 正例和反例都要验证。

### 12.7 修改 `APIClient`

高风险模块，必须检查：

- 正常请求。
- API 4xx/5xx 返回 Response。
- 网络异常转 `APITransportError`。
- read-only。
- circuit。
- rate limit。
- trace headers。
- 日志脱敏。
- request history。
- all原有 API、UI、E2E。

### 12.8 修改失败 hook

需要验证：

- API 失败有请求历史和分类。
- UI 失败有截图和分类。
- 截图失败不覆盖原始测试失败。
- setup/teardown 失败也有合适上下文。
- trace 在 hook 执行时仍存在。

## 13. flaky 用例维护

### 13.1 哪些情况可以重试

可以使用：

```python
pytest.mark.flaky(
    reruns=2,
    reruns_delay=1,
    only_rerun=["APITransportError"],
)
```

这只表示短暂环境失败可重试。

### 13.2 哪些情况必须登记

只有已确认长期不稳定、且暂时不能修复的用例才使用：

```python
@pytest.mark.known_flaky(
    issue="ISSUE-123",
    owner="qa-team",
    expires="2026-12-31",
    reason="等待异步索引修复",
)
```

不要把环境故障长期标记为 known_flaky。

### 13.3 到期处理

执行收集：

```powershell
uv run pytest --collect-only -q --env=dev
```

过期 marker 会阻止收集。

处理：

1. 修复用例。
2. 删除 marker。
3. 更新 issue。
4. 重新运行回归。

## 14. Docker 维护

### 14.1 构建

```powershell
cd E:\python-pytest-ci-cd-ui-api
docker compose build
```

### 14.2 运行三通道

```powershell
docker compose up --build `
  --abort-on-container-exit `
  --exit-code-from automation
```

预期：

```text
90 passed
2 passed
1 passed
```

### 14.3 日志

```powershell
docker compose logs --no-color app
docker compose logs --no-color automation
```

### 14.4 清理

```powershell
docker compose down
```

不要无确认执行 `down -v`。

## 15. CI 维护

修改 `.github/workflows/ci.yml` 后：

1. 本地运行 `docker compose config`。
2. 本地运行三通道。
3. 提交并推送分支。
4. 在 GitHub Actions 查看结果。
5. 检查 Job Summary。
6. 检查 artifacts。
7. 检查 Allure Pages。

CI 失败优先看：

- Ruff。
- Compose config。
- Docker build。
- app healthcheck。
- tests step。
- analytics step。

## 16. analytics 维护

输入文件：

```text
flaky-parallel.json
flaky-serial.json
flaky-smoke.json
```

输出：

```text
dashboard.json
history.json
summary.md
```

常见排查：

- 没有报告：检查 flaky 文件是否生成。
- JSON 解析失败：检查文件是否完整。
- 趋势没有增长：检查 history 缓存和 run-id。
- 重复计数：检查 report-dir 中是否有旧通道文件。

## 17. 常见问题

### 问题：直接运行 `pytest` 报 `--html` 未识别

原因：用了全局 pytest。

正确：

```powershell
uv run pytest
```

### 问题：`venv\Scripts\python.exe` 不存在

```powershell
uv venv venv --python 3.11
uv pip install --python venv\Scripts\python.exe -r requirements-dev.lock
```

### 问题：Playwright 找不到 Chromium

```powershell
cd automation
uv run playwright install chromium
```

### 问题：`allure` 命令找不到

检查 Allure CLI 是否在 PATH；或直接使用 HTML 报告。

### 问题：`database is locked`

检查：

- 是否同时启动多个会写同一 SQLite 的进程。
- teardown 是否及时关闭连接。
- DBClient 的 busy timeout。

### 问题：prod smoke 无法访问 API

当前 prod 是 `.invalid` 占位配置，不连接真实生产。它用于验证安全门禁，不代表生产已接入。

## 18. 用例提交检查清单

- [ ] 测试只验证一个业务行为。
- [ ] 文件名和函数名符合 pytest 规则。
- [ ] 有 smoke/regression/serial 标记。
- [ ] 使用 fixture，不复制鉴权。
- [ ] 使用 service/page object。
- [ ] 数据唯一。
- [ ] teardown 清理。
- [ ] 失败上下文足够。
- [ ] 专项测试通过。
- [ ] 完整回归通过。
- [ ] Ruff 通过。
- [ ] 项目记忆更新。

## 19. 每日、每周、每月维护

### 每日

- 查看 CI 是否通过。
- 处理新增失败。
- 不盲目重跑环境故障。

### 每周

- 查看 flaky 和失败聚类趋势。
- 清理过期 known_flaky。
- 更新已失效页面对象或 schema。

### 每月

- 更新依赖并锁文件。
- 复验 Docker 和 CI。
- 清理废弃测试。
- 审视生产巡检范围。
- 更新运行手册和协作规范。

## 20. 推荐学习顺序

1. 按本手册运行一次完整回归。
2. 用 `--setup-show` 观察一条 E2E fixture。
3. 新增并运行一条 API 测试。
4. 新增并运行一条 UI 测试。
5. 人为制造断言失败，阅读 HTML/Allure。
6. 修改 page object 或 schema。
7. 运行 Docker 三通道。
8. 阅读 analytics 和 CI。

完成以上步骤后，就具备日常编写测试用例、定位失败和维护当前框架的基础能力。
