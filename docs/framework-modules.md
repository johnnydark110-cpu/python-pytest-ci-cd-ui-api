# 自动化测试框架功能模块说明

## 文档信息

- 目标读者：不了解框架开发、需要开始编写和维护测试用例的人员
- 阅读前提：先阅读 `docs/framework-architecture.md`
- 文档范围：`automation/` 全部功能模块，以及与框架运行直接相关的 Docker 和 CI
- 使用原则：每个模块先理解“职责和边界”，再阅读实现细节

相关文档：

- [框架结构关系图](framework-architecture.md)
- [完整使用与维护手册](framework-user-manual.md)
- [日常运行手册](runbook.md)

## 1. 模块总表

| 模块 | 类型 | 主要职责 | 测试编写时是否直接使用 |
|---|---|---|---|
| `pytest.ini` | 配置 | 测试发现、marker、HTML 报告 | 间接 |
| `pyproject.toml` | 配置 | Python 项目、依赖和 Ruff 规则 | 间接 |
| `conftest.py` | pytest 插件/fixture | 组装环境、资源、hook 和清理 | 经常通过参数间接使用 |
| `config/*.yaml` | 环境配置 | base_url、超时、只读、trace、限流、熔断 | 间接 |
| `config/settings.py` | 配置模型 | 读取和校验 YAML 与环境变量 | 通过 `settings` fixture |
| `config/execution_profile.py` | 策略 | 环境与 full/regression/smoke 门禁 | 间接 |
| `core/api_client.py` | 基础设施 | 统一 HTTP、日志、trace、请求保护和异常 | 通过 service 使用 |
| `core/exceptions.py` | 基础设施 | 框架异常分类 | 断言和排障时使用 |
| `core/logger.py` | 基础设施 | 日志、trace 注入、敏感字段脱敏 | 间接 |
| `core/trace_context.py` | 基础设施 | 每条测试 trace_id 和流量标签 | 间接，排障时读取 |
| `core/request_context.py` | 基础设施 | 按测试保存请求响应历史 | 失败 hook 自动使用 |
| `core/request_guard.py` | 基础设施 | 最小请求间隔、三态熔断 | 间接 |
| `core/allure_utils.py` | 报告 | JSON 和截图附件 | 自动或显式调用 |
| `core/schema_validator.py` | 契约 | JSON Schema 加载与校验 | API/契约测试使用 |
| `core/yaml_loader.py` | 数据 | YAML 数据驱动加载 | 参数化测试使用 |
| `core/db_client.py` | 数据验证 | 查询和清理 SQLite 测试数据 | API/E2E teardown 使用 |
| `core/web_driver.py` | UI 基础设施 | Playwright 与 Chromium 生命周期 | 通过 page fixture |
| `core/__init__.py` | 门面 | 汇总导出核心 API | 测试和服务 import |
| `services/auth_service.py` | 业务服务 | 注册、登录、获取 token | API 鉴权用例 |
| `services/order_service.py` | 业务服务 | 订单 CRUD 与查询参数 | API/E2E 用例 |
| `services/token_manager.py` | 业务基础设施 | token 缓存、有效性检查和刷新 | `token` fixture |
| `pages/base_page.py` | UI 基础 | locator、点击、输入、等待、截图 | 页面对象继承 |
| `pages/login_page.py` | 页面对象 | 登录表单和登录状态 | UI/E2E 用例 |
| `pages/order_page.py` | 页面对象 | 订单新增、搜索、编辑和删除 | UI/E2E 用例 |
| `utils/data_generator.py` | 测试数据 | 唯一用户和订单输入 | 通过 `data_factory` |
| `testdata/orders.yaml` | 数据驱动数据 | 订单参数化输入 | 订单数据驱动测试 |
| `testdata/schemas/*.json` | 契约 | 响应字段、类型和额外字段约束 | 契约测试 |
| `tests/api/` | 测试 | API 成功与失败场景 | 直接编写 |
| `tests/ui/` | 测试 | UI 行为和页面对象 | 直接编写 |
| `tests/e2e/` | 测试 | UI + API + DB 旅程 | 直接编写 |
| `tests/unit/` | 测试 | 框架能力隔离验证 | 框架维护时编写 |
| `report_analytics.py` | 报告分析 | 合并 flaky、聚类、趋势 | CI/维护使用 |
| `Dockerfile` | 环境 | app 与 automation 镜像 | 执行环境维护 |
| `docker-compose.yml` | 环境 | 三通道测试编排 | 执行和 CI 维护 |
| `.github/workflows/ci.yml` | CI | 自动测试、artifact、Pages | 维护者使用 |

## 2. 一条测试用例如何协作

### 2.1 API 用例

```text
test function
→ conftest fixture 注入
→ service 方法
→ APIClient
→ app API
→ 原始 Response
→ test 断言
→ fixture teardown
→ 报告
```

### 2.2 UI 用例

```text
test function
→ page fixture
→ page object
→ BasePage
→ Playwright
→ app frontend/backend
→ expect 显式等待
→ test 额外断言
→ context/page teardown
```

### 2.3 E2E 用例

```text
UI 创建/操作
→ API 验证业务事实
→ JSON Schema 验证契约
→ DBClient 验证持久化
→ API/UI 清理
→ fixture 兜底清理
```

## 3. pytest 配置模块

### 3.1 `pytest.ini`

作用：

- 指定测试目录 `testpaths = tests`。
- 规定 `test_*.py`、`Test*`、`test_*` 的发现规则。
- `--strict-markers` 禁止未注册 marker。
- 自动生成 `reports/report.html`。
- 注册 `smoke`、`regression`、`serial`、`known_flaky`。

在测试编写中的协作：

```python
pytestmark = [
    pytest.mark.regression,
    pytest.mark.serial,
]
```

- `smoke`：快速基础检查。
- `regression`：更广的业务回归。
- `serial`：不能进入并行 worker 的关键 UI/E2E。
- `known_flaky`：带 issue、owner、过期时间的已知不稳定债务。

常见错误：

- marker 拼写错误会被 strict marker 拒绝。
- 关键 UI 用例漏写 `serial` 可能与其他 UI 测试并行。
- `known_flaky` 缺少元数据会导致 collection 阶段失败。

### 3.2 `pyproject.toml`

作用：

- 定义独立 uv 项目。
- 区分运行时依赖和开发依赖。
- 配置 Ruff 的 first-party 包识别。

运行时依赖：

- `httpx`：HTTP 客户端。
- `pydantic-settings`：环境配置。
- `pyyaml`：YAML 配置与数据。

开发依赖：

- pytest、pytest-html、pytest-xdist、pytest-rerunfailures。
- Playwright、Faker、jsonschema、Allure。

维护注意：

- 新依赖必须同时更新 `pyproject.toml` 和 `uv.lock`。
- 不应在未说明情况下使用全局 pip 安装。

## 4. `conftest.py`

位置：`automation/conftest.py`

它是 pytest 插件和项目 fixture 的中心。

### 4.1 命令行参数

```text
--env=dev|staging|prod
--suite=full|regression|smoke
--flaky-report=<path>
```

### 4.2 collection 阶段

`pytest_configure` 和 `pytest_collection_modifyitems`：

1. 解析环境和执行档位。
2. 拒绝 prod regression/full。
3. 校验 known_flaky 字段和过期日期。
4. 按 suite 取消选择不适用测试。

安全意义：

- 即使测试文件存在，生产环境也不会执行 regression。
- 档位过滤发生在测试正文执行前。

### 4.3 fixture 清单

| fixture | 作用 |
|---|---|
| `browser_manager` | 创建 session 级 Chromium |
| `browser_context` | 每条测试独立 browser context、加载配置和 trace 头 |
| `page` | 每条测试独立 Page |
| `test_trace` | 创建 trace_id |
| `request_history_capture` | 创建请求历史 |
| `settings` | 读取环境 YAML |
| `db_client` | 创建数据库客户端 |
| `base_url` | 提供根地址 |
| `api_client` | 创建 HTTP 客户端 |
| `auth_service` | 创建鉴权服务 |
| `data_factory` | 创建动态数据工厂 |
| `auth_user` | 生成用户并 teardown 清理 |
| `token_manager` | 注册用户和管理 token |
| `token` | 返回有效 token |
| `order_service` | 创建订单业务服务 |
| `order_data` | 生成订单输入 |
| `created_order` | API 创建订单并 teardown 删除 |

### 4.4 report hooks

`pytest_runtest_makereport`：

- 读取 known_flaky 元数据。
- 对失败异常进行分类。
- 附加失败分类 JSON。
- UI 测试失败时截图。
- 附加请求历史、trace 和流量标签。

`pytest_runtest_logreport`：

- 将每次 call 结果写入 `FlakyAttemptLedger`。

`pytest_sessionfinish`：

- 主进程写 flaky JSON，xdist worker 不写。

### 4.5 编写测试时如何协作

普通测试通常不需要直接调用 conftest 函数，只需写参数：

```python
def test_order_can_be_queried(
    order_service: OrderService,
    created_order: tuple[OrderData, dict],
) -> None:
    expected, _ = created_order
    response = order_service.list_orders(
        query=expected.title,
    )
    assert response.status_code == 200
```

pytest 会自动构造依赖。

## 5. config 模块

### 5.1 `config/dev.yaml`

用途：

- 本地 `127.0.0.1:8000`。
- 允许写。
- 不限速。
- 默认 traffic tag `automation.dev`。

### 5.2 `config/staging.yaml`

用途：

- 预发 `127.0.0.1:8001`。
- 允许 regression。
- 请求间隔 0.2 秒。
- 默认 `automation.staging`。

### 5.3 `config/prod.yaml`

用途：

- 当前使用不可解析的占位域名。
- `read_only=true`。
- 请求间隔 1 秒。
- 环境策略只允许 smoke。

### 5.4 `config/settings.py`

核心职责：

- Pydantic 类型校验。
- YAML 读取。
- 环境变量覆盖。
- 阻止未知字段。

字段：

| 字段 | 含义 |
|---|---|
| `environment` | dev/staging/prod |
| `base_url` | 被测系统根地址 |
| `timeout_seconds` | HTTP 超时 |
| `verify_ssl` | 是否校验证书 |
| `read_only` | 是否阻止写请求 |
| `traffic_tag` | 流量标签 |
| `min_request_interval_seconds` | 请求最小间隔 |
| `circuit_failure_threshold` | 熔断失败阈值 |
| `circuit_recovery_seconds` | 熔断恢复窗口 |
| `database_path` | SQLite 路径 |

环境变量前缀：

```text
AUTOMATION_<字段名大写>
```

### 5.5 `config/execution_profile.py`

职责：

- 保存环境策略。
- 解析默认 suite。
- 拒绝不安全的 environment/suite 组合。
- 告诉 pytest 使用哪个 marker 过滤。

重要规则：

```text
dev → full
staging → regression
prod → smoke only
```

## 6. core 模块

### 6.1 `api_client.py`

职责：

- 统一 `httpx.Client`。
- 设置 base_url、超时、SSL 和默认头。
- 自动添加 trace 和 traffic headers。
- 执行只读、熔断和限流。
- 记录请求、响应和耗时。
- 把传输异常转换为 `APITransportError`。
- 支持注入 MockTransport 做单元测试。

主要方法：

- `request`
- `get`
- `post`
- `put`
- `delete`
- `close`
- 上下文管理器。

请求顺序：

```text
URL
→ read_only
→ circuit
→ rate limit
→ trace
→ request log
→ HTTP
→ circuit success/failure
→ response log
→ history
```

测试编写协作：

- 不直接实例化 APIClient。
- 通过 service 发请求。
- 单元测试使用 MockTransport。

### 6.2 `exceptions.py`

| 异常 | 含义 |
|---|---|
| `AutomationError` | 框架异常基类 |
| `APIClientError` | API 客户端异常基类 |
| `ReadOnlyViolationError` | 只读模式阻止写请求 |
| `CircuitOpenError` | 熔断器阻止请求 |
| `APITransportError` | 网络/传输失败 |
| `APIResponseError` | service 要求成功但响应不符合 |

测试编写协作：

- 正常 HTTP 4xx/5xx 通常返回 Response。
- 只有 service 需要抛错时使用 `APIResponseError`。
- 重试策略只识别 `APITransportError`。

### 6.3 `logger.py`

职责：

- 统一 `automation.*` logger。
- 日志格式增加 trace_id。
- 递归脱敏敏感字段。
- 格式化 JSON。

自动脱敏字段：

```text
authorization
cookie
set-cookie
token
access_token
refresh_token
password
api_key
x-api-key
```

测试编写协作：

- 不直接打印 token 或密码。
- 需要记录复杂对象时使用 `format_log_data()`。

### 6.4 `trace_context.py`

职责：

- 每条测试创建 trace_id。
- 保存 traffic_tag。
- 生成 API/浏览器请求头。
- 通过 ContextVar 隔离并发测试。

关键函数：

- `start_trace_context`
- `stop_trace_context`
- `get_trace_context`
- `get_trace_id`

### 6.5 `request_context.py`

职责：

- 每条测试开始一个请求历史。
- APIClient 在成功或传输失败时写入一次 exchange。
- 失败 hook 读取历史并附加 Allure。

测试编写协作：

- 通常不需要手工调用。
- 自定义请求工具若希望进入报告，应调用 `record_request_exchange()`。

### 6.6 `request_guard.py`

`RequestRateLimiter`：

- 保证同一客户端相邻请求有最小间隔。
- 使用锁保护计数。
- 间隔为 0 时不等待。

`CircuitBreaker`：

- `closed`：正常请求。
- `open`：拒绝请求。
- `half_open`：恢复窗口后允许一次探测。
- 传输成功关闭。
- 传输失败重新打开。

测试编写协作：

- 捕获 `CircuitOpenError` 时应检查环境，不要立刻绕开。
- HTTP 4xx/5xx 不算传输失败。

### 6.7 `allure_utils.py`

功能：

- `attach_redacted_json()`：脱敏后附件。
- `attach_screenshot()`：附加 PNG。

测试编写协作：

- API step 由 APIClient 自动添加。
- UI 失败截图由 hook 自动完成。
- 自定义证据可使用 `attach_redacted_json()`。

### 6.8 `schema_validator.py`

功能：

- 加载并校验 JSON Schema。
- 汇总字段路径和错误。

测试示例：

```python
validate_json_contract(
    response.json(),
    ORDER_SCHEMA,
    label="订单详情响应",
)
```

失败会抛 `AssertionError`，因此归入 `product_assertion` 分诊。

### 6.9 `yaml_loader.py`

功能：

- 读取 YAML 列表。
- 要求每条数据为对象。
- 要求非空唯一字符串 `id`。

用于参数化数据驱动测试。

### 6.10 `db_client.py`

能力：

- 判断 user/session/order 是否存在。
- 删除 session。
- 按用户名删除用户、session、order。

注意：

- 当前实现绑定订单系统 SQLite 表结构。
- 不能直接视为通用数据库层。

测试编写协作：

- 测试结束前验证数据库状态。
- auth_user teardown 使用它做最终清理。

### 6.11 `web_driver.py`

`BrowserManager` 职责：

- session 级启动/关闭 Playwright 和 Chromium。
- 为每条测试创建 context。
- 设置 viewport。
- 上下文管理器保证关闭。

### 6.12 `core/__init__.py`

作用：

- 统一导出 API、浏览器、DB、trace、日志、异常、schema、flaky 类型。
- 让测试使用稳定导入入口。

不是业务模块，不应放入订单逻辑。

### 6.13 `core/flaky_policy.py`

职责：

- 将异常初步分类为 environment、configuration、product_assertion、framework_or_test 或 unknown。
- 校验 `known_flaky` 的 issue、owner、expires、reason。
- 汇总测试 call 结果、rerun 次数和最终状态。
- 为主进程输出 flaky JSON。

测试协作：

- `pytest.mark.flaky` 表示允许按异常类型重试。
- `pytest.mark.known_flaky` 表示已登记的不稳定债务。
- 断言失败不会自动认定为产品缺陷，而是进入 `product_assertion` 等待人工分诊。

## 7. services 模块

### 7.1 `auth_service.py`

方法：

- `register`
- `login`
- `get_token`

返回原始 `httpx.Response`：

- 让测试可断言 201、401、409、422。

`get_token` 额外验证：

- 状态码 200。
- JSON 是对象。
- token 是非空字符串。

### 7.2 `order_service.py`

方法：

- `create_order`
- `get_order`
- `list_orders`
- `update_order`
- `delete_order`

职责：

- 保存订单路径。
- 生成 payload。
- 自动加入 Bearer token。
- 返回原始 Response。

`list_orders` 参数：

- `page`：页码。
- `page_size`：每页数量。
- `query`：可选标题关键字，映射为查询参数 `q`。

### 7.3 `token_manager.py`

职责：

- 避免每次测试重复登录。
- 缓存 token。
- 调用 validator 检查是否有效。
- 无效时重新登录。
- 支持 `force_refresh=True`。

它与 `auth_user`、`auth_service`、`api_client` 共同组成 token fixture。

## 8. pages 模块

### 8.1 `base_page.py`

功能：

- `goto`
- `by_test_id`
- `wait_for_visible`
- `click`
- `fill`
- `text`
- `select_option`
- `screenshot`

原则：

- locator 使用稳定 `data-testid`。
- 等待使用 Playwright `expect()`。
- 不使用固定 `sleep`。

### 8.2 `login_page.py`

功能：

- 打开登录页。
- 填账号密码。
- 提交。
- 等待登录成功。
- 等待错误提示。

### 8.3 `order_page.py`

功能：

- 等待订单面板。
- 创建订单。
- 搜索订单。
- 按标题定位行。
- 等待订单及字段。
- 编辑订单。
- 删除订单并处理 confirm。
- 等待订单消失。

测试编写协作：

- UI 测试调用业务页面方法。
- 测试中不要直接写 locator。

## 9. utils 与 testdata

### 9.1 `data_generator.py`

数据模型：

- `UserData`
- `OrderData`

生成规则：

- 用户名带 UUID 后缀。
- 密码符合长度约束。
- 订单标题唯一。
- 金额大于 0。
- 状态限定在允许集合。

### 9.2 `testdata/orders.yaml`

包含多组订单创建数据：

- 正常订单。
- 最小金额。
- 空白标题。
- 零金额。
- 负金额。
- 非法状态。

### 9.3 `testdata/schemas/`

| 文件 | 契约 |
|---|---|
| `auth_response.json` | token、username、role |
| `order.json` | 单个订单 |
| `order_list.json` | 分页订单列表 |

Schema 禁止额外字段，并限制字段类型、金额和状态。

## 10. tests 模块

### 10.1 `tests/api/`

- `test_auth.py`：注册和登录。
- `test_order.py`：订单 CRUD、失败参数、用户隔离。
- `test_order_data_driven.py`：YAML 参数化。
- `test_response_contracts.py`：JSON Schema。
- `test_data_lifecycle.py`：动态数据持久化与隔离。
- `test_db_client.py`：数据库清理。
- `test_token_manager.py`：token 缓存与刷新。

### 10.2 `tests/ui/`

- `test_browser_wiring.py`：页面加载与上下文隔离。
- `test_base_page_wiring.py`：BasePage 基础交互。
- `test_login_ui.py`：登录成功和失败。
- `test_order_ui.py`：订单 UI CRUD。
- `test_trace_headers.py`：浏览器 trace 头。

### 10.3 `tests/e2e/`

`test_user_journey.py`：

- UI 登录。
- UI 创建订单。
- API 查询和 Schema。
- DB 校验。
- UI 搜索回显。
- API 删除。
- API 404 和 DB 校验。
- UI 消失验证。

### 10.4 `tests/unit/`

| 文件 | 验证内容 |
|---|---|
| `tests/unit/test_execution_profile.py` | dev/staging/prod 默认档位和非法组合拒绝 |
| `tests/unit/test_mock_and_stub.py` | MockTransport、StubAuthService、Mock 调用契约 |
| `tests/unit/test_read_only_policy.py` | GET 放行和 POST/PUT/PATCH/DELETE 阻断 |
| `tests/unit/test_trace_context.py` | trace 唯一性、请求头覆盖保护和请求历史元数据 |
| `tests/unit/test_request_guard.py` | 最小请求间隔、三态熔断和传输失败计数 |
| `tests/unit/test_flaky_policy.py` | 失败分类、known_flaky 校验和 rerun 汇总 |
| `tests/unit/test_result_analytics.py` | 通道合并、失败聚类、历史趋势和 Markdown |

单元测试不应依赖真实服务。

### 10.5 阶段一基础测试

| 文件 | 验证内容 |
|---|---|
| `tests/test_smoke.py` | pytest 能发现并执行最小用例 |
| `tests/test_assertions.py` | 相等、成员、大小和字典断言 |
| `tests/test_fixtures.py` | function/session fixture 生命周期 |
| `tests/test_parametrize.py` | 同一测试函数驱动多组参数 |
| `tests/test_data_generator.py` | 用户和订单动态数据生成 |
| `tests/test_config_wiring.py` | `--env`、YAML、Settings、APIClient 接线 |

这些测试同时承担学习和框架回归作用。修改 fixture、配置或数据工厂后，应至少运行对应基础测试。

## 11. 报告分析模块

### 11.1 `report_analytics.py`

输入：

```text
flaky-parallel.json
flaky-serial.json
flaky-smoke.json
```

或本地：

```text
flaky-summary.json
```

处理：

1. 合并重复 nodeid。
2. 保留更严重状态。
3. 合并 failure categories。
4. 按 category/module/issue 聚类。
5. 追加或替换 run history。
6. 生成 Markdown。

输出：

- `dashboard.json`
- `history.json`
- `summary.md`

当前状态严重程度：

```text
failed > flaky > skipped > passed
```

## 12. Docker 与 CI

### 12.1 `Dockerfile`

- `app`：安装根项目依赖并启动 FastAPI。
- `automation`：安装 uv、自动化锁依赖、Chromium。

### 12.2 `docker-compose.yml`

- 固定测试网络。
- app 使用固定 IP，避免 Chromium 对内部主机名 HTTPS 升级。
- automation 挂载 reports/screenshots/app 数据卷。
- 三通道：

```text
parallel: 90
serial: 2
smoke: 1
```

### 12.3 `.github/workflows/ci.yml`

- GitHub Actions 中执行 Ruff。
- Compose config。
- 构建镜像。
- 启动 app。
- 三通道测试。
- flaky analytics。
- artifacts。
- Job Summary。
- Allure GitHub Pages。

## 13. 编写新测试时模块如何协作

### API 测试

```text
test
├── auth_user
├── token/order_service
├── OrderService
├── APIClient
└── assert
```

### UI 测试

```text
test
├── auth_user/token
├── login_page
├── order_page
├── BasePage
├── Playwright
└── assert
```

### 混合 E2E

```text
test
├── page/LoginPage/OrderPage
├── order_service/APIClient
├── schema_validator
├── db_client
├── Allure
└── teardown
```

## 14. 模块修改影响范围

| 修改模块 | 高风险影响 |
|---|---|
| `conftest.py` | 全部测试 |
| `APIClient` | 全部 API 与 E2E 的 API 步骤 |
| `Settings` | 全部环境的地址、安全、请求保护 |
| `Auth/Token` | 所有需要鉴权的 API/UI/E2E |
| `DBClient` | 数据清理和数据库断言 |
| `BasePage` | 全部 UI 测试 |
| `OrderService` | 全部订单 API/E2E |
| `OrderPage` | 订单 UI/E2E |
| `DataFactory` | API/UI/E2E 数据唯一性 |
| `schema` | 契约测试 |
| analytics | 报告和趋势，不影响业务执行 |

## 15. 维护原则

- 修 bug 时先加一条能复现的测试。
- 改通用模块时运行专项和完整回归。
- 改 UI locator 时更新 page object，不把 locator 放进测试。
- 改接口路径时更新 service，不更新所有用例。
- 改环境时更新 YAML/Settings 测试。
- 改清理逻辑时验证数据库前后状态。
- 改失败 hook 时人为制造失败检查 Allure。
- 改 analytics 时同时测试重复 nodeid、失败和 flaky 场景。
