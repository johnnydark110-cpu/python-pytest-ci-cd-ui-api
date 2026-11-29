# 自动化测试框架结构关系图

## 文档信息

- 适用项目：`E:\python-pytest-ci-cd-ui-api`
- 自动化框架目录：`automation/`
- 被测系统目录：`app/`
- 目标读者：第一次接触自动化框架的手工测试人员、新加入项目的开发人员
- 文档目标：从整体到调用链理解“测试如何被 pytest 发现、fixture 如何组装资源、UI/API 请求如何到达被测系统、失败如何进入报告、数据如何清理”

相关文档：

- [全部模块详细说明](framework-modules.md)
- [完整使用与维护手册](framework-user-manual.md)
- [日常运行手册](runbook.md)

## 1. 先理解三个边界

```text
app/          被测产品，不能反向依赖 automation/
automation/   自动化测试框架与测试用例
docs/         学习路线、运行手册、协作规范和项目记忆
```

依赖方向必须保持：

```text
automation/ → HTTP / 浏览器 → app/
```

自动化框架可以访问被测系统公开的页面和接口，但不能导入 `app/backend` 内部模块来绕过真实接口测试。

## 2. 系统全景

```mermaid
flowchart LR
    Developer[测试人员] --> CLI[uv run pytest]
    CLI --> PyTest[pytest]
    PyTest --> Conf[automation/conftest.py]
    Conf --> Config[config/Settings]
    Conf --> Fixtures[共享 fixtures]
    Fixtures --> Services[services 业务封装]
    Fixtures --> Pages[pages 页面对象]
    Services --> APIClient[core/APIClient]
    Pages --> Playwright[Playwright]
    APIClient --> App[app 被测系统]
    Playwright --> App
    APIClient --> Observe[trace / 日志 / Allure / 请求历史]
    App --> SQLite[(SQLite)]
    Fixtures --> DBClient[DBClient]
    DBClient --> SQLite
    PyTest --> Reports[HTML / Allure / flaky JSON]
    Reports --> Analytics[失败聚类与趋势]
    Analytics --> CI[GitHub Actions / Pages]
```

## 3. 目录与职责

```text
python-pytest-ci-cd-ui-api/
├── app/
│   ├── backend/                    FastAPI 后端
│   │   ├── auth.py                 Bearer token 鉴权
│   │   ├── database.py             SQLite 连接与表结构
│   │   ├── main.py                 FastAPI 应用入口
│   │   ├── schemas.py              Pydantic 请求/响应模型
│   │   └── routers/
│   │       ├── auth.py             注册和登录接口
│   │       └── orders.py           订单 CRUD 接口
│   └── frontend/                   原生 HTML/CSS/JS
├── automation/
│   ├── pytest.ini                  pytest 行为和 marker
│   ├── pyproject.toml              uv 项目与依赖
│   ├── conftest.py                 pytest 插件、fixture 和生命周期 hook
│   ├── config/                     环境、执行档位和安全配置
│   ├── core/                       通用底层能力
│   ├── services/                   当前订单系统的 API 业务封装
│   ├── pages/                      当前订单系统的 UI 页面对象
│   ├── utils/                      动态测试数据
│   ├── testdata/                   YAML 数据与 JSON Schema
│   ├── tests/                      API、UI、E2E 和单元测试
│   ├── report_analytics.py         flaky 聚类与趋势
│   └── reports/                    运行时报告，不提交 Git
├── Dockerfile                      多阶段 app/automation 镜像
├── docker-compose.yml              容器化测试编排
├── .github/workflows/ci.yml        CI、artifact、Allure Pages、analytics
└── docs/                           教学和运维文档
```

## 4. 框架分层

```mermaid
flowchart TD
    A[测试层 tests/] --> B[fixture 组装层 conftest.py]
    B --> C[业务封装层 services/]
    B --> D[页面对象层 pages/]
    B --> E[数据与数据库层 utils/ DBClient]
    C --> F[底层客户端 APIClient]
    D --> G[BasePage / BrowserManager]
    F --> H[被测系统]
    G --> H
    E --> I[测试数据库]
    B --> J[横切能力]
    J --> J1[trace]
    J --> J2[日志与脱敏]
    J --> J3[限流与熔断]
    J --> J4[Allure 附件]
    J --> J5[flaky 汇总]
```

| 层级 | 目录 | 应该做什么 | 不应该做什么 |
|---|---|---|---|
| 测试层 | `tests/` | 描述业务场景、调用步骤、做业务断言 | 不直接写 HTTP、不直接写 locator |
| fixture 层 | `conftest.py` | 组装依赖、准备数据、清理资源、注册 hook | 不塞入大量具体业务步骤 |
| 业务层 | `services/` | 封装接口路径、payload 和认证头 | 不依赖浏览器、不写 UI locator |
| 页面层 | `pages/` | 封装 locator、等待和页面动作 | 不直接访问数据库 |
| 基础设施层 | `core/` | HTTP、日志、trace、报告、限流、熔断、验证 | 不包含具体订单业务 |
| 数据层 | `utils/`、`testdata/` | 生成和管理测试输入与契约 | 不执行完整业务断言 |

## 5. pytest 启动流程

```mermaid
sequenceDiagram
    participant User as 测试人员
    participant Pytest as pytest
    participant Plugin as conftest.py
    participant Settings as Settings
    participant Fixture as fixtures
    participant Test as test function
    participant Target as 被测系统
    participant Report as 报告/清理

    User->>Pytest: uv run pytest --env=dev
    Pytest->>Plugin: pytest_addoption / pytest_configure
    Plugin->>Plugin: 校验 env + suite
    Pytest->>Plugin: pytest_collection_modifyitems
    Plugin->>Plugin: 校验 known_flaky 并过滤档位
    Pytest->>Fixture: 解析测试函数参数
    Fixture->>Settings: 加载 YAML + 环境变量
    Fixture->>Fixture: 创建 client、用户、token、page、数据
    Pytest->>Test: 执行测试正文
    Test->>Target: UI/API 操作
    Target-->>Test: 页面/HTTP 响应
    Test-->>Pytest: assert 结果
    Pytest->>Plugin: makereport / logreport
    Plugin->>Report: Allure、失败上下文、flaky ledger
    Fixture->>Report: teardown 删除订单/用户/session/浏览器
    Pytest-->>User: HTML / Allure / flaky JSON
```

必须理解 pytest 的执行顺序不是“先执行所有 setup 再统一跑测试”，而是每条测试根据自己的 fixture 依赖构造一条 setup/teardown 链。

## 6. fixture 关系图

### 6.1 E2E 用例参数

`test_user_journey.py` 的主要参数：

```python
page
auth_user
order_data
order_service
db_client
```

依赖图：

```mermaid
flowchart TD
    Page[page] --> BrowserContext[browser_context]
    BrowserContext --> BrowserManager[browser_manager]
    BrowserContext --> TestTrace[test_trace]
    BrowserContext --> BaseURL[base_url]
    BrowserContext --> Settings[settings]
    TestTrace --> Settings
    RequestHistory[request_history_capture] --> TestTrace
    BaseURL --> Settings
    APIClient[api_client] --> BaseURL
    APIClient --> Settings
    AuthService[auth_service] --> APIClient
    DataFactory[data_factory] --> Faker[TestDataFactory]
    DBClient[db_client] --> Settings
    AuthUser[auth_user] --> DataFactory
    AuthUser --> DBClient
    TokenManager[token_manager] --> AuthService
    TokenManager --> AuthUser
    TokenManager --> APIClient
    Token[token] --> TokenManager
    OrderService[order_service] --> APIClient
    OrderService --> Token
    OrderData[order_data] --> DataFactory
```

### 6.2 fixture 作用域

| fixture | 作用域 | 核心作用 |
|---|---|---|
| `browser_manager` | session | 整个测试会话只启动一次 Chromium |
| `settings` | session | 加载当前环境配置 |
| `base_url` | session | 提供被测系统根地址 |
| `api_client` | session | 复用 HTTP 连接池和请求保护状态 |
| `auth_service` | session | 共享无状态鉴权服务 |
| `data_factory` | session | 共享 Faker 数据工厂 |
| `db_client` | session | 提供数据库查询与清理 |
| `browser_context/page` | function | 每条 UI 测试独立浏览器状态 |
| `test_trace` | function | 每条测试独立 trace_id |
| `request_history_capture` | function | 每条测试独立请求历史 |
| `auth_user` | function | 每条测试唯一用户并在结束后清理 |
| `order_data` | function | 每条测试唯一订单输入 |
| `token_manager/token` | function | 每条测试用户 token 生命周期 |
| `order_service` | function | 绑定当前测试 token 的订单服务 |

## 7. API 测试调用链

以“查询订单列表”为例：

```text
tests/api/test_order.py
→ order_service fixture
→ OrderService.list_orders()
→ _auth_headers()
→ APIClient.get()
→ APIClient.request()
→ 只读检查
→ 熔断检查
→ 最小请求间隔
→ trace 请求头
→ 请求日志 / Allure 请求附件
→ httpx.Client
→ FastAPI GET /api/orders
→ SQLite
→ httpx.Response
→ 熔断成功计数
→ 响应日志 / Allure 响应附件
→ record_request_exchange()
→ 测试断言
```

```mermaid
sequenceDiagram
    participant Test as API Test
    participant Service as OrderService
    participant Client as APIClient
    participant Guard as readonly/rate/circuit
    participant HTTP as httpx
    participant API as FastAPI
    participant DB as SQLite

    Test->>Service: list_orders(page, page_size, query)
    Service->>Client: get(path, params, auth headers)
    Client->>Guard: 安全检查与流量保护
    Client->>Client: 注入 trace 和流量标签
    Client->>HTTP: GET /api/orders
    HTTP->>API: HTTP 请求
    API->>DB: SELECT orders WHERE user_id
    DB-->>API: 行数据
    API-->>HTTP: JSON + 状态码
    HTTP-->>Client: Response
    Client-->>Service: 原始 Response
    Service-->>Test: 原始 Response
    Test->>Test: 状态码、字段、Schema 断言
```

## 8. UI 测试调用链

```text
tests/ui/test_order_ui.py
→ login_page / order_page fixture
→ LoginPage / OrderPage
→ BasePage
→ Playwright Locator
→ Chromium
→ app/frontend HTML/JS
→ fetch API
→ FastAPI
```

```mermaid
sequenceDiagram
    participant Test as UI Test
    participant Page as Page Object
    participant Base as BasePage
    participant PW as Playwright
    participant Browser as Chromium
    participant FE as Frontend JS
    participant API as FastAPI

    Test->>Page: 登录/新增/搜索/编辑
    Page->>Base: fill/click/select/wait
    Base->>PW: data-testid locator
    PW->>Browser: DOM 操作
    Browser->>FE: 用户行为
    FE->>API: fetch HTTP
    API-->>FE: JSON
    FE-->>Browser: 更新 DOM
    Base->>Base: expect() 显式等待
    Page-->>Test: Locator / 成功状态
```

UI 请求与 API 测试的关键区别：

- 浏览器请求不经过 Python `APIClient`。
- 浏览器 trace 头由 `browser_context.set_extra_http_headers()` 注入。
- 生产只读不能仅依赖 `APIClient`；因此生产环境同时只能执行 smoke。

## 9. 混合 E2E 调用链

```mermaid
flowchart TD
    Start[测试开始] --> Login[UI 登录]
    Login --> Create[UI 创建订单]
    Create --> APIList[API 搜索订单]
    APIList --> Schema[校验 order_list schema]
    Schema --> DBExist[DBClient 确认订单存在]
    DBExist --> Detail[API 查询详情]
    Detail --> UiSearch[UI 搜索并回显]
    UiSearch --> Delete[API 删除订单]
    Delete --> Check404[API 确认 404]
    Check404 --> DBAbsent[DBClient 确认无订单]
    DBAbsent --> UiAbsent[UI 确认订单消失]
    UiAbsent --> CleanupFixture[auth_user teardown]
    CleanupFixture --> End[测试结束]
```

这条路径体现三个验证平面：

1. UI：用户能否看见并操作。
2. API：后端是否返回正确业务响应。
3. DB：数据是否真正保存或删除。

## 10. 数据生命周期

```mermaid
stateDiagram-v2
    [*] --> UserGenerated
    UserGenerated --> OrderInputGenerated
    OrderInputGenerated --> UIOrApiCreate
    UIOrApiCreate --> VerifyExistence
    VerifyExistence --> Delete
    Delete --> VerifyAbsent
    VerifyAbsent --> UserCleanup
    UserCleanup --> [*]
```

各层责任：

- `TestDataFactory`：只生成数据。
- `auth_user`：负责用户生成和最终清理。
- `created_order`：通过 API 创建订单，teardown 删除并验证 404。
- E2E 测试：通过 UI 创建，显式 API 删除，并验证 DB/UI 均无残留。
- `DBClient`：最终兜底清理用户、session 和订单。

## 11. 失败观测链路

```mermaid
flowchart LR
    Fail[测试失败] --> Hook[pytest_runtest_makereport]
    Hook --> Classify[classify_failure]
    Hook --> Screenshot[UI 失败截图]
    Hook --> History[请求历史]
    Hook --> Allure[Allure 附件]
    Hook --> Ledger[FlakyAttemptLedger]
    Ledger --> FlakyJSON[flaky-*.json]
    FlakyJSON --> Analytics[report_analytics.py]
    Analytics --> Dashboard[dashboard.json]
    Analytics --> Trend[history.json]
    Analytics --> Summary[summary.md]
    Summary --> Actions[GitHub Job Summary]
    Allure --> Pages[GitHub Pages]
```

失败时通常应能看到：

- 测试 nodeid。
- 失败阶段 setup/call/teardown。
- trace_id 和 traffic_tag。
- 请求 URL、方法、查询参数、请求头、请求体。
- 响应状态码、响应头、响应体、耗时。
- 页面截图。
- 失败分类和分诊建议。

## 12. 配置与安全链路

```text
--env
→ Settings.from_yaml(config/<env>.yaml)
→ AUTOMATION_* 环境变量覆盖
→ read_only / traffic_tag / rate / circuit / database_path
→ 产品 fixture
→ APIClient / BrowserContext / DBClient
```

规则：

- `dev` 默认 full。
- `staging` 默认 regression。
- `prod` 默认且只允许 smoke。
- `prod` 必须 read-only。
- 框架层阻止 POST/PUT/PATCH/DELETE。
- 生产 suite 门禁阻止回归测试进入执行阶段。

## 13. 横向能力与主链关系

| 横向能力 | 介入点 | 解决的问题 |
|---|---|---|
| trace | test setup、API 头、浏览器头、日志 | 关联一条测试内的所有动作 |
| 请求历史 | API request/response | 失败时还原请求上下文 |
| Allure | API 步骤、失败附件 | 可视化诊断 |
| 限流 | 请求发送前 | 降低目标系统压力 |
| 熔断 | 传输失败前后 | 防止故障时重试风暴 |
| flaky 分类 | 失败报告产生时 | 区分环境、断言、配置和框架问题 |
| analytics | 测试完成后 | 聚类失败并观察趋势 |
| Docker/CI | 测试外部 | 复现环境和自动运行 |

## 14. 依赖方向

正确：

```text
tests → conftest fixtures → services/pages → core → 被测系统
```

错误：

```text
core → tests
core → 当前订单业务
pages → 数据库
services → 页面 locator
app → automation
```

## 15. 学习阅读顺序

建议始终从一条真实测试向下追：

1. `tests/e2e/test_user_journey.py`
2. test 参数对应的 fixture
3. `LoginPage` / `OrderPage`
4. `OrderService`
5. `APIClient.request`
6. `DBClient`
7. `pytest_runtest_makereport`
8. `FlakyAttemptLedger`
9. `report_analytics.py`

不要一上来逐文件阅读 `core/`，否则很难理解每个类为何存在。

## 16. 框架扩展点

新增产品通常需要增加：

- 环境 YAML。
- 产品 `Settings`。
- 产品 API service。
- 产品 page object。
- 产品数据工厂。
- 产品数据库适配器。
- 产品测试数据和 schema。
- 产品 fixture 组装。

通用核心只有在多个产品都需要同一能力时，才应抽取到框架包。

## 17. 常见误解

### 误解 1：UI 测试也会经过 APIClient

不会。UI 页面中的 `fetch()` 由 Chromium 发出。APIClient 只处理 Python 测试主动调用的 API。

### 误解 2：测试通过就说明数据清理了

不一定。必须检查 API 404、数据库记录和 fixture teardown。

### 误解 3：4xx/5xx 一定触发熔断

不会。熔断只统计传输层失败。4xx/5xx 表明 HTTP 服务已返回响应。

### 误解 4：fixture 参数必须全部在函数体中使用

参数可以用于声明 fixture 依赖和执行顺序，例如 `browser_context(..., test_trace)`。

### 误解 5：重试能让测试变稳定

重试只能处理短暂环境故障，不能修复错误断言、产品缺陷或框架代码问题。

## 18. 架构验收要点

- 测试正文不出现裸 HTTP。
- UI locator 集中在 page object。
- 鉴权头集中在 service/client。
- 动态数据带唯一标识。
- teardown 可证明数据消失。
- API 失败有请求响应上下文。
- UI 失败有截图。
- trace_id 可贯穿日志与请求。
- 环境和执行档位不能绕过。
- 生产只读有双重保护。
- 静态分析、单元测试、完整回归和 Docker 三通道均可执行。

## 19. 日常维护的架构视角

维护时先判断修改落在哪一层：

| 修改内容 | 应修改的位置 | 不应扩散到 |
|---|---|---|
| 产品接口路径或 payload | `services/` | 所有测试函数 |
| 页面元素或点击步骤 | `pages/` | 所有 UI 测试 |
| 环境地址和请求保护 | `config/`、`Settings` | 硬编码到测试 |
| 用户或订单数据生成 | `utils/`、fixture | 每条测试复制随机代码 |
| HTTP、trace、日志、熔断 | `core/` | service 和 test 重复实现 |
| 数据清理 | fixture teardown、`DBClient` | 测试正文临时 SQL |
| 失败分类与报告 | `conftest.py` hook、reporting 模块 | 手工截图和手工日志 |
| CI 通道和产物 | Docker、GitHub Actions | 本地测试业务代码 |

每次框架维护都应遵守：

1. 先写或运行可复现问题的最小测试。
2. 只修改职责对应的层级。
3. 运行专项测试。
4. 运行完整回归。
5. 涉及 Docker 或 CI 时执行对应复验。
6. 更新项目记忆和运行文档。
