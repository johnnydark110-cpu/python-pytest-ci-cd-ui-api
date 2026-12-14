# 西门子自动化软件测试工程师面试应对与学习计划

## 文档定位

本文基于当前简历和岗位 JD 整理，目标是让候选人在不依赖外部网页的情况下完成一套可执行的面试准备。

适用岗位：

```text
自动化软件测试工程师
自动化测试开发工程师
SDET
测试框架开发
```

本文覆盖：

- 西门子常见招聘流程的准备工作。
- JD 与简历的逐项匹配。
- 自我介绍、项目讲述和行为面试。
- Python、pytest、API、UI、多端、Docker、CI/CD、测试理论、性能、缺陷分析。
- RTC 质量数据的真实边界。
- AI 辅助测试的边界。
- 英文自我介绍、Bug 报告和测试报告模板。
- 21 天学习计划和全真模拟方案。

> 说明：西门子包含多个业务集团、地区和产品线，具体面试流程可能因岗位、业务部和招聘团队不同而变化。本文把流程写成“常见准备模型”，不声称某一次招聘一定完全按照这个顺序执行。所有技术内容都可以直接学习，不需要再打开外部网页。

---

# 第一部分：先确定面试主线

## 1. 你的定位

你的面试主线应该是：

> 我是一个有多年软件测试经验、能够独立设计和维护 Python 自动化框架、把测试接入 CI/CD，并能够从需求、风险、缺陷和版本质量角度支持交付的测试开发工程师。

不要把自己讲成：

```text
只会使用 AI 写测试的人
只做执行用例的人
只会 RTC 数据分析的人
只懂某个工具的人
```

## 2. 这份岗位最看重的能力

按优先级排列：

1. Python 编程能力和代码质量。
2. 自动化测试框架设计。
3. 测试理论、测试类型和测试策略。
4. CI/CD、Docker 和工程化交付。
5. API 自动化及接口质量。
6. UI/多端自动化和稳定性。
7. 缺陷定位、根因分析和跨团队协作。
8. 英文书面沟通。
9. 工业软件场景下的质量、安全和可追溯意识。

## 3. 简历中的四个核心证据

### 证据一：测试生命周期

```text
需求评审
测试策略和计划
风险分析
用例设计
手工功能测试
API/UI 自动化
Bug 生命周期
回归和上线前质量评估
```

### 证据二：自动化规模

```text
约 150 个 API
约 2,000 个自动化测试项
API 负责广覆盖
UI 负责关键用户路径
```

### 证据三：工程化

```text
Python + pytest
Docker
GitHub Actions / Jenkins
Allure
测试数据生命周期
失败日志和报告
```

### 证据四：多端和复杂场景

```text
Windows / macOS / Web / Android / iOS
SDK 基础功能
RTC 质量指标采集、清洗和报告
多端协作、弱网、重连和状态一致性
```

---

# 第二部分：西门子面试流程准备模型

## 1. 常见流程

不同业务部门可能采用不同组合，但可以按下面准备：

```text
简历筛选
→ HR / Recruiter 电话
→ 技术初筛
→ 编程或白板题
→ 技术深挖或项目面试
→ 跨团队/行为面试
→ 英文沟通或书面测试
→ Offer / 背景与入职流程
```

## 2. 每个阶段怎么准备

### 阶段一：简历筛选

关注：

- Python 和自动化关键词是否明确。
- 是否有框架开发，不只是“使用过 pytest”。
- 是否有 CI/CD 和工程化。
- 是否有测试理论和质量负责人经历。
- 是否有英文能力。
- 是否有工业领域或复杂系统经验。

准备：

- 首屏突出 Python、pytest、API/UI 框架、150 API、2000 测试项、Docker、CI/CD。
- 避免首屏大量 AI 工具名。
- 简历中的每个数字、库名和项目都要能解释。

### 阶段二：HR / Recruiter 电话

常见问题：

- 简单介绍自己。
- 为什么看机会？
- 为什么选择这个岗位？
- 当前工作职责和离职原因。
- 期望地点、薪资和到岗时间。
- 英文沟通能力。

回答方式：

```text
先给动机
-> 说与岗位的匹配点
-> 说明长期方向
-> 不贬低前公司
```

### 阶段三：技术初筛

常见内容：

- Python 基础。
- pytest fixture、参数化和断言。
- API 自动化。
- UI 自动化基本概念。
- 设计一个测试场景。
- 对 CI/CD 的理解。
- 一个缺陷如何定位。

准备重点：

- 不抢答，先确认问题边界。
- 先说定义，再说项目实践和取舍。
- 不熟悉的技术明确说边界，不硬编。

### 阶段四：编程题 / 白板题

可能形式：

- 现场写函数。
- 在线编程。
- 给一段代码找问题。
- 设计一个测试工具或框架。
- 代码 review。

常见题目：

- 统计日志状态并排序。
- 对数据去重和分组。
- 写重试装饰器。
- 写上下文管理器。
- 解析 JSON/YAML。
- 实现 token 缓存。
- 把重复测试脚本重构为可复用函数。

回答顺序：

```text
确认输入输出
-> 说明边界
-> 写最小实现
-> 补异常和测试
-> 说复杂度、可维护性和扩展
```

### 阶段五：技术深挖 / 项目面试

会围绕简历：

- 150 个 API 和 2000 个测试项怎么统计？
- 框架怎么分层？
- 为什么 UI 测试少？
- 测试数据怎么隔离？
- CI 失败如何处理？
- 多端状态如何定位？
- RTC 数据具体做了什么？
- AI 在哪些环节使用？

准备：

- 每个项目准备一个 1 分钟版本。
- 每个项目准备一个失败定位故事。
- 每个技术选择准备一个“为什么这样做”和“有什么取舍”。

### 阶段六：跨团队 / 行为面试

关注：

- 质量责任。
- 团队协作。
- 需求和设计评审。
- 风险沟通。
- 和开发意见不一致。
- 紧急版本。
- 漏测和复盘。
- 英文沟通。

回答公式：

```text
Situation 场景
-> Task 责任
-> Action 行动
-> Result 结果
-> Reflection 反思
```

### 阶段七：英文环节

可能形式：

- 英文自我介绍。
- 用英文说明项目。
- 写英文 Bug 报告。
- 用英文描述测试策略。
- 阅读英文需求或邮件。

准备：

- 不要背很长句子。
- 用短句、结构化表达。
- 先准备 60 秒版本和 3 个技术主题。

---

# 第三部分：自我介绍

## 1. 30 秒版本

> 我有 16 年软件测试经验，近 8 年主要做跨平台测试开发和自动化。我的工作覆盖需求评审、测试计划、风险分析、用例设计、手工功能测试、API/UI 自动化、缺陷跟踪、回归和上线前质量评估。技术上使用 Python、pytest、Requests、Docker、GitHub Actions/Jenkins 和 Allure，做过 Windows、macOS、Web、Android、iOS 多端测试。我参与过 RTC 项目的 SDK 基础功能、多端接入和质量数据分析，也使用 AI 辅助代码理解、测试设计和问题定位，但最终结果由人工和实际测试验证。

## 2. 2 分钟版本

> 我有 16 年软件测试经验，近 8 年主要聚焦测试开发和自动化。现在主要负责多端企业协作、Web/SDK 和复杂业务系统的质量保障。

> 我的工作范围从前期需求评审、测试策略、风险分析和用例设计，到中期的功能测试、API/UI 自动化、测试执行和缺陷跟踪，再到后期的回归、版本质量评估和上线判断。

> 自动化方面，我参与建设过 Python + pytest 的 API/UI 一体化框架，项目覆盖约 150 个 API、约 2000 个自动化测试项。框架按 Client、Service、Page Object、Fixture/Hook、测试数据和报告层拆分。API 测试覆盖业务规则、异常、权限和鉴权，UI 测试主要覆盖关键用户路径。测试环境通过 Docker 固化，CI 接入过 GitHub Actions 和 Jenkins，报告统一到 Allure。

> 多端方面，我做过 Windows、macOS、Web、Android、iOS 的功能和测试策略，也参与过 SDK 基础功能、多端接入和 RTC 质量指标的数据采集、清洗、基线对比和报告分析。我的 RTC 工作主要是质量数据，不是底层编解码或协议研发。

> 我认为自己适合这个岗位的原因是：既能写 Python 自动化代码和框架，也能从测试理论、风险和版本质量角度做判断。AI 是我提高效率的工具，不是替代测试责任的手段。

## 3. 60 秒项目重点版

> 我最能代表自己的项目是 API/UI 自动化框架。项目接口数量较多，手工回归成本高，测试人员也容易重复处理 token、URL 和断言。我参与建设了 Python + pytest 的分层框架，把 Client、Service、Page Object、Fixture、测试数据和报告拆开。项目覆盖约 150 个 API 和约 2000 个测试项，API 负责广覆盖，UI 覆盖关键用户路径。环境使用 Docker，CI 使用 GitHub Actions/Jenkins，失败时保留请求、响应、日志和 Allure 报告。这个项目体现了我从测试设计到工程落地的能力。

---

# 第四部分：项目故事

## 1. API/UI 自动化框架

### 回答结构

```text
痛点：重复请求、鉴权、数据和断言
目标：可维护、可扩展、能接入 CI
动作：分层、fixture、数据生命周期、报告
结果：150 API、2000 测试项、关键 UI
取舍：API 广覆盖，UI 风险优先
```

### 参考回答

> 项目里接口数量较多，手工回归成本高，而且测试人员容易重复处理 token、URL、header 和断言。我参与建设 Python + pytest 的 API/UI 自动化框架。

> 框架按 API Client、Service、Page Object、Fixture/Hook、测试数据和断言层拆分。Client 负责请求、超时、日志和基础异常；Service 负责接口路径、payload 和鉴权；Page Object 负责页面操作；Fixture 负责用户、token、浏览器和数据生命周期；报告层统一 Allure、请求响应和失败证据。

> 项目覆盖约 150 个 API、约 2000 个自动化测试项。API 负责业务规则、异常、权限和参数组合，UI 负责关键用户流程和跨层场景。测试环境通过 Docker 固化，CI 使用 GitHub Actions/Jenkins，报告统一归档。

### 追问：为什么 UI 自动化少？

> API 执行快、稳定、维护成本低，适合广覆盖；UI 执行慢、维护成本高，适合关键用户路径和跨层集成。我的策略不是把所有手工用例都变成 UI 自动化，而是 API 做业务规则覆盖，UI 做用户可见行为和关键 E2E。

### 追问：2000 个测试项是什么口径？

> 150 是接口数量，2000 是 pytest 测试项，包含参数化展开。大部分是 API 测试，UI 只覆盖核心路径。实际统计口径需要在面试前确认，不能把测试函数数量和参数化展开数量混在一起。

### 追问：框架最难点是什么？

> 不是把请求发出去，而是鉴权和 token 生命周期、多端状态、测试数据隔离、失败取证和 CI 稳定性。框架越扩展，数据清理和资源生命周期越重要。

## 2. OneApp / WorksON 多端项目

### 参考回答

> OneApp/WorksON 是企业协作平台，覆盖 Windows、macOS、Web、Android 和 iOS，业务包括登录鉴权、会议、音视频、屏幕共享、弱网重连和多端联动。我负责多端测试策略、功能测试、API/UI 自动化和 CI/CD。

> 多端测试不能只在每个平台重复执行相同用例。我会先梳理业务链路和数据状态，再验证一个端发起后其他端是否同步、断线恢复后是否正确、不同平台对窗口、权限、通知和媒体处理是否一致。

### 追问：五端差异

- Windows/macOS：窗口、进程、系统权限、通知、多窗口。
- Web：浏览器兼容、缓存、Cookie、刷新、页面请求。
- Android/iOS：设备权限、前后台、生命周期、网络切换和真机差异。

### 追问：偶现问题

> 先记录版本、平台、账号、网络和时间，再收日志、接口返回、客户端状态和截图；接着缩小最小复现步骤，判断是数据、环境还是产品问题，不先盲目重跑。

## 3. WorksIris 与 RTC 数据

### 必须坚持的边界

```text
SDK 基础功能和多端接入：我负责测试
RTC 音视频质量、网络稳定性数据：我参与采集、清洗、基线对比和报告
编解码、传输协议、弱网算法：不是我的主要研发职责
```

### 参考回答

> WorksIris 是实时音视频 SDK。我负责 SDK 基础功能、多端接入和测试矩阵验证，也参与 RTC 音视频质量、网络稳定性指标的采集、清洗、基线对比和报告分析。

> 我的工作偏测试质量和数据分析，不是底层协议研发。我会统一版本、设备、网络和时间窗口，处理缺失值和异常，做版本基线比较，再输出质量报告，支持回归评估和问题定位。

### 追问：你懂 WebRTC 吗？

> 我了解 RTC 测试和质量数据分析相关部分，但不是 RTP/RTCP、SDP、ICE 或音视频算法专家。底层问题会和 SDK/研发一起定位，我负责测试场景、数据、复现和质量证据。

## 4. Teamboard

### 参考回答

> Teamboard 是实时协作白板 SaaS，涉及 Board、Member、Team API 和实时事件同步。我负责 API、多端协同测试、Web UI/API 自动化和 CI/CD。

### 追问：并发/重连

> 准备多用户或多端同时编辑、移动和删除，验证事件顺序、最终状态、冲突处理、重复消息和断线恢复；关键流程串行执行，避免共享业务对象互相污染。

## 5. Notice Tool / Biz Tool

### 参考回答

> 公告与发布平台链路包括管理端、API、Scheduler、MQTT、客户端、DeepLink 和 URL Map。我负责版本规则、调度投递、取消/重发、去重、数据锁和跨端路由测试，也做 Web UI/API 自动化和发布回归。

### 追问：重复投递

> 检查去重键和幂等，重复触发调度，验证取消、重发和延迟投递；结合消息 ID、MQTT 消费日志和客户端展示定位。

---

# 第五部分：21 天可执行学习计划

每天建议 2 到 3 小时：

```text
45 分钟学习概念
60 分钟写代码
30 分钟对照项目
15 分钟口述和复盘
```

## 第 1 天：岗位和简历对齐

目标：

- 把 JD 关键词映射到简历。
- 确定 150 API、2000 测试项的真实口径。
- 准备 30 秒自我介绍。

任务：

1. 写出岗位要求的 10 个关键词。
2. 每个关键词写一条简历证据。
3. 写出自己的三个项目故事。
4. 录音一次自我介绍。

验收：

- 能不看简历讲出三个项目。
- 不把个人项目 93 个测试项和公司 2000 个测试项混淆。

## 第 2 天：测试理论

学习：

- 单元、集成、系统、验收测试。
- 功能、性能、稳定性、兼容性。
- 测试计划、测试用例、测试报告。
- 风险优先和测试金字塔。

练习：

给“订单提交流程”设计一套测试策略：

```text
哪些用单元测试
哪些用 API 测试
哪些用 UI 测试
哪些必须手工
哪些需要性能或稳定性
```

## 第 3 天：Python 基础

学习：

- list、tuple、dict、set。
- 可变/不可变对象。
- 浅拷贝、深拷贝。
- `is` 和 `==`。
- 列表/字典推导式。
- 排序和去重。

练习：

读取一组 API 状态数据，统计 passed、failed、skipped，按数量排序输出。

## 第 4 天：函数、闭包、装饰器

学习：

- 函数是一等对象。
- 嵌套函数和闭包。
- 装饰器。
- `functools.wraps`。
- `*args`、`**kwargs`。

练习：

手写一个只重试 TimeoutError 的 retry 装饰器。

验收：

- 能解释 TokenManager 的 validator 为什么是回调函数。

## 第 5 天：异常和上下文管理器

学习：

- `try/except/else/finally`。
- 自定义异常。
- `raise ... from ...`。
- `__enter__`、`__exit__`。
- 资源释放。

练习：

实现一个 DemoClient，正常和异常退出都关闭资源。

## 第 6 天：OOP 和类型注解

学习：

- 类、实例属性。
- 继承和组合。
- 依赖注入。
- dataclass。
- Protocol。
- Callable。
- 类型注解和 `cast`。

练习：

把一个大函数拆成 HttpClient、Service 和 Test 三层。

## 第 7 天：迭代器和生成器

学习：

- iterable 和 iterator。
- `iter`、`next`。
- `yield`。
- 惰性计算。
- fixture 的 setup/teardown。

练习：

逐行读取 JSONL 日志，统计状态和耗时，不一次读入整个文件。

## 第 8 天：文件和配置

学习：

- `pathlib`。
- 文本、JSON、YAML。
- 环境变量。
- 配置优先级。
- Pydantic 校验。

练习：

实现默认配置、YAML 覆盖、环境变量覆盖和类型校验。

## 第 9 天：日志和脱敏

学习：

- logging 的 logger、handler、formatter、filter。
- 日志级别。
- 请求日志。
- 敏感字段递归脱敏。

练习：

给 dict、list 和嵌套 JSON 做脱敏，覆盖 token、password、Authorization、Cookie。

## 第 10 天：pytest 基础

学习：

- 用例发现。
- fixture。
- scope。
- yield。
- conftest。
- 参数化。
- marker。

练习：

写 session 和 function fixture，观察启动和清理顺序。

## 第 11 天：pytest hook 和报告

学习：

- `pytest_configure`。
- `pytest_collection_modifyitems`。
- `pytest_runtest_makereport`。
- `pytest_runtest_logreport`。
- `pytest_sessionfinish`。
- 失败截图、日志和附件。

练习：

给失败测试自动附加异常信息和当前环境 JSON。

## 第 12 天：API 自动化

学习：

- HTTP 方法、状态码、header、cookie。
- token 和 Bearer。
- timeout、retry、连接池。
- 4xx/5xx 和传输异常。
- Service 分层。

练习：

实现一个统一 Client，提供 GET/POST 和上下文管理。

## 第 13 天：Mock、Stub 和契约

学习：

- Mock 和 Stub 区别。
- MockTransport。
- 测试替身边界。
- JSON Schema 契约。
- OpenAPI 概念。

练习：

用 MockTransport 验证 URL、header、body 和响应解析，不访问真实网络。

## 第 14 天：UI 自动化

学习：

- Page Object。
- 定位器。
- 显式等待。
- BrowserContext。
- 截图和失败取证。
- 多端 UI 差异。

练习：

写出登录页 Page Object 和异常密码场景。

## 第 15 天：多端和 SDK

学习：

- Windows/macOS 窗口和进程。
- Web 缓存和浏览器。
- Android/iOS 权限和生命周期。
- SDK 初始化、权限、回调和生命周期。

练习：

为一个跨端登录场景列出平台差异和测试步骤。

## 第 16 天：Docker

学习：

- 镜像和容器。
- Dockerfile。
- 多阶段构建。
- volume。
- healthcheck。
- 依赖锁定。

练习：

画出 app 和 automation 两个镜像的构建和执行流程。

## 第 17 天：CI/CD

学习：

- GitHub Actions。
- Jenkins Pipeline。
- GitLab CI。
- Azure Pipelines。
- cache、artifact、secret、quality gate。

练习：

画一条从提交到报告的流水线，并写出每个阶段的失败处理。

## 第 18 天：性能测试

学习：

- 负载、压力、峰值、耐久。
- RPS/TPS。
- P50/P95/P99。
- 错误率、CPU、内存、连接数。
- 基线、阈值和瓶颈。

练习：

给一个查询接口写性能测试方案，包含业务模型、数据、并发、指标和退出条件。

## 第 19 天：缺陷分析与质量判断

学习：

- 缺陷复现和证据。
- 环境/产品/配置/框架分类。
- Bug 严重级和优先级。
- 回归范围和上线判断。

练习：

准备一个真实失败案例，按“现象→证据→根因→修复→回归→防复发”讲述。

## 第 20 天：RTC 和 AI 边界

学习：

- RTC 数据采集、清洗、基线和报告。
- 不冒充编解码/协议专家。
- AI 使用边界、错误控制、敏感信息保护。

练习：

录一段 90 秒回答：“你在 RTC 项目中做了什么？”

## 第 21 天：全真模拟

进行一场 60 分钟模拟：

```text
5 分钟自我介绍
15 分钟 Python 和框架
10 分钟 API/UI
10 分钟 CI/CD 和 Docker
5 分钟 RTC/AI
10 分钟行为面试
5 分钟反问
```

---

# 第六部分：Python 学习内容

## 1. 数据结构

### 必须理解

| 类型 | 特点 | 测试场景 |
|---|---|---|
| list | 有序、可变、可重复 | 测试步骤、结果列表 |
| tuple | 有序、不可变 | 固定配置、键 |
| dict | 键值映射 | JSON、配置、响应 |
| set | 无序、不重复 | 去重、成员判断 |

### 常见面试题

#### 为什么不能用 list 作为 set 元素或 dict key？

> list 可变且不可哈希，不能保证哈希值稳定。

#### 浅拷贝和深拷贝

> 浅拷贝只复制外层，嵌套对象仍共享；深拷贝递归复制嵌套对象。

#### `is` 和 `==`

> `is` 比较对象身份，`==` 比较值。判断 None 用 `is None`。

## 2. 函数、闭包、装饰器

### 闭包

```python
def build_validator(expected):
    def validator(token):
        return token == expected
    return validator
```

解释：

- 外层函数返回内层函数。
- 内层函数保留对外层变量的访问。
- 适合依赖注入和测试替身。

### 装饰器

```python
from functools import wraps

def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("before", func.__name__)
        result = func(*args, **kwargs)
        print("after", func.__name__)
        return result
    return wrapper
```

面试问题：

- 为什么使用 `functools.wraps`？
- 装饰器如何做重试？
- 装饰器会不会改变函数签名？
- 装饰器适合什么横切逻辑？

## 3. 异常

```python
class AutomationError(Exception):
    pass

class APITransportError(AutomationError):
    pass

try:
    do_request()
except TimeoutError as exc:
    raise APITransportError("request timeout") from exc
```

需要理解：

- 业务 HTTP 错误和网络传输错误的区别。
- 异常链。
- 不要吞异常。
- 不要捕获所有 `BaseException`。
- 只重试明确可重试的异常。

## 4. 上下文管理器

```python
class Client:
    def __enter__(self):
        self.resource = connect()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.resource.close()
```

为什么：

- 正常退出和异常退出都能关闭资源。
- 适合 HTTP Client、浏览器、文件和临时目录。

## 5. OOP 和组合

推荐关系：

```text
OrderService 组合 APIClient
AuthService 组合 APIClient
TokenManager 组合 AuthService
Page Object 组合 Page
```

不要为了复用随意做多重继承。

常见问题：

- 为什么 APIClient 要设计成类？
- 为什么 Service 不继承 APIClient？
- 为什么用组合而不是都继承基类？
- 依赖注入如何方便测试？

## 6. 类型注解

```python
from collections.abc import Callable
from dataclasses import dataclass

@dataclass(frozen=True)
class OrderData:
    title: str
    amount: float

Validator = Callable[[str], bool]
```

需要理解：

- 类型注解不是运行时校验。
- Pydantic 更适合外部输入。
- dataclass 适合内部简单结构。
- Protocol 适合行为接口。
- `cast` 不改变运行时对象。

## 7. 迭代器和生成器

```python
def read_json_lines(path):
    with open(path, encoding="utf-8") as file:
        for line in file:
            yield parse_line(line)
```

为什么：

- 惰性读取。
- 适合大日志。
- fixture 的 yield 前是 setup，后是 teardown。

## 8. 文件、JSON、YAML、日志

### 文件

```python
from pathlib import Path

content = Path("config.yaml").read_text(encoding="utf-8")
```

### JSON

```python
import json

data = json.loads(content)
text = json.dumps(data, ensure_ascii=False, indent=2)
```

### YAML

```python
import yaml

data = yaml.safe_load(content)
```

### 日志

```python
import logging

logger = logging.getLogger("automation")
logger.info("request finished")
```

需要理解：

- 配置优先级。
- 未知字段拒绝。
- 日志级别。
- 敏感字段脱敏。
- 不直接打印 token、password、Cookie。

## 9. 线程、进程、协程

### 对比

| 模型 | 适合 | 注意 |
|---|---|---|
| 线程 | I/O 等待 | GIL、共享状态和锁 |
| 进程 | CPU 密集、隔离 | 资源开销、进程间不共享内存 |
| 协程 | 大量异步 I/O | 事件循环、异步资源和取消 |
| xdist | 测试项并行 | worker 进程和 fixture 隔离 |

### 核心回答

> 异步解决单个测试内部的 I/O 并发，xdist 解决多个测试项的进程级并行。二者不是替代关系。

## 10. requests/httpx

### 必会

- `Session`/`Client` 复用连接。
- timeout 必须设置。
- headers、params、json。
- 状态码和响应体。
- 连接错误和超时的区别。
- `httpx.MockTransport`。
- 同步 Client 和异步 Client。

### 常见回答

> requests 生态成熟，适合已有的同步框架；httpx 同时支持同步/异步和 MockTransport。如果现有框架稳定，不为了换库而换库；新增能力按项目需求引入。

---

# 第七部分：pytest 和框架

## 1. fixture

fixture 负责：

- 资源创建。
- 依赖注入。
- 环境隔离。
- setup/teardown。
- 失败清理。

```python
@pytest.fixture
def token(auth_service):
    value = auth_service.get_token()
    try:
        yield value
    finally:
        auth_service.delete_session(value)
```

## 2. scope

```text
session：配置、HTTP Client、浏览器进程
function：用户、token、页面、临时业务数据
```

## 3. hook

```python
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.failed:
        attach_failure_evidence(item, report)
```

hook 适合：

- 收集测试。
- 过滤测试。
- 失败附件。
- 会话汇总。

## 4. marker

```python
pytestmark = [
    pytest.mark.regression,
    pytest.mark.serial,
]
```

marker 应注册并使用 strict markers。

## 5. 框架设计回答

> 框架应把 HTTP、业务、页面、数据、生命周期、断言和报告分开。公共能力放在 core，产品业务放在 service/page，测试层只描述场景。新增产品通过适配层接入，不修改公共核心。

---

# 第八部分：API 和契约测试

## 1. API 测试边界

API 测试重点：

- 状态码。
- 响应结构和字段。
- 鉴权和权限。
- 参数校验。
- 业务规则。
- 幂等和异常。

## 2. 鉴权

```text
登录/注册
→ 获取 token
→ Authorization: Bearer token
→ 验证 token
→ 过期刷新
→ 清理 session
```

token 属于敏感信息，不写入日志、截图、Allure 或 AI prompt。

## 3. 错误处理

```text
HTTP 4xx/5xx：保留 Response，由测试断言
连接失败、DNS、超时：转换为传输异常
断言失败：不重试
```

## 4. 契约测试

契约测试验证：

- 字段是否存在。
- 类型是否正确。
- 枚举是否合法。
- 是否允许额外字段。

契约测试不替代业务值测试、权限测试和数据库测试。

## 5. MockTransport

```python
def handler(request):
    return httpx.Response(
        200,
        json={"ok": True},
        request=request,
    )

transport = httpx.MockTransport(handler)
client = httpx.Client(
    base_url="https://fake.test",
    transport=transport,
)
```

解释：

> Transport 是 HTTP 发送策略。httpx 发送时调用 `transport.handle_request(request)`；MockTransport 内部调用 handler，所以不会走真实 DNS/TCP/TLS。

---

# 第九部分：UI 和多端

## 1. Page Object

测试层：

```python
login_page.open()
login_page.login(username, password)
login_page.assert_logged_in()
```

页面对象负责：

- 定位器。
- 等待。
- 点击、输入、选择。
- 业务状态判断。
- 截图。

## 2. 等待

不要使用固定 sleep。

应该等待：

- 元素可见。
- 元素可编辑。
- 文本出现。
- 页面跳转。
- 接口完成。

## 3. 多端

| 平台 | 关注点 |
|---|---|
| Windows/macOS | 窗口、进程、系统权限、通知 |
| Web | DOM、缓存、Cookie、刷新 |
| Android/iOS | 设备权限、前后台、生命周期、真机 |

## 4. UI 失败排查

```text
截图/URL
→ 定位器和等待
→ 接口请求和响应
→ 浏览器/客户端日志
→ 权限和数据
→ 最小复现
```

---

# 第十部分：Docker 与 CI/CD

## 1. Docker

镜像负责：

- Python 运行时。
- pytest 依赖。
- 浏览器和控制依赖。
- 测试代码。
- 报告生成工具。

容器负责一次执行；报告、截图和日志必须输出到挂载目录或 artifact。

## 2. CI 流水线

```text
checkout
→ lint/unit
→ build test image
→ start test environment
→ healthcheck
→ API smoke/regression
→ key UI/E2E
→ Allure/JUnit artifact
→ notify/gate
```

## 3. GitHub Actions / Jenkins / GitLab CI / Azure

共同概念：

- trigger。
- runner/agent。
- stages。
- cache。
- secret。
- artifact。
- quality gate。
- notification。

不需要死记每家 YAML，面试时说明这些概念和迁移关系即可。

## 4. CI 失败处理

> 先看失败阶段：依赖、构建、启动、健康检查还是测试；测试失败再看环境、数据、产品还是用例；不在原因不明时反复重跑。

---

# 第十一部分：性能与稳定性

## 1. 性能测试类型

```text
负载测试：预期负载下的响应
压力测试：超过正常负载后的退化
峰值测试：短时间突增
耐久测试：长时间稳定运行
```

## 2. 指标

- RPS/TPS。
- P50、P95、P99。
- 错误率。
- CPU、内存、连接数。
- 超时和重试。

## 3. 设计步骤

```text
业务模型
→ 核心链路
→ 并发/到达率
→ 独立数据
→ 基线和阈值
→ 执行
→ 资源监控
→ 瓶颈和报告
```

## 4. 重要回答

> 性能测试不应混在普通功能回归里，也不应对生产环境做未授权压测。应先有业务模型、数据、阈值和停止条件。

---

# 第十二部分：缺陷分析与协作

## 1. 缺陷报告结构

```text
标题
环境/版本
前置条件
最小复现步骤
期望结果
实际结果
日志/请求/截图
影响范围
```

## 2. 失败分类

```text
环境：服务、网络、DNS、依赖
配置：URL、secret、只读、开关
产品断言：业务结果和接口契约不符
框架：fixture、客户端、页面对象
未知：保留完整证据后人工分析
```

## 3. 和开发分歧

> 先回到需求、接口契约和用户影响，用日志、请求响应、截图和复现步骤说明；产品预期不清楚时邀请产品确认。

## 4. 紧急版本

> 收敛变更范围和高风险路径，验证核心流程、相关回归和回滚条件；无法覆盖的范围形成风险记录并加强上线监控。

---

# 第十三部分：RTC 数据能力

## 1. 正确表述

```text
SDK 基础功能和多端接入：负责测试
RTC 音视频质量和网络稳定性数据：参与采集、清洗、基线对比和报告
底层协议和算法：不是主要研发职责
```

## 2. 数据工作流程

```text
确定指标和场景
→ 采集
→ 时间窗和版本对齐
→ 缺失/异常值处理
→ 基线对比
→ 异常场景筛选
→ 报告和质量判断
```

## 3. 被问到底层协议

> 我会明确自己的边界，不编造协议实现；我负责测试场景、质量指标和证据，底层问题与 SDK 研发协同定位。

---

# 第十四部分：AI 辅助测试

## 1. 适合场景

- 阅读陌生代码。
- 分析调用链和影响面。
- 整理测试场景。
- 起草测试代码草稿。
- 调整 Docker/CI 脚本。
- 初步分析日志和 Bug。
- 整理 Jira/Wiki。

## 2. 不适合场景

- 直接决定业务预期。
- 运行时代替确定性断言。
- 自动修改生产权限。
- 自动关闭缺陷。
- 自动标记 flaky。
- 接触 token、Cookie、密码和生产数据。

## 3. 验证流程

```text
人工 review
→ 静态检查
→ 小范围执行
→ 专项测试
→ 完整回归
→ 检查数据清理和安全边界
```

## 4. 标准回答

> AI 是效率工具，不是质量责任主体。它可以帮助我更快地理解代码和生成草稿，但测试预期、数据生命周期、生产安全和最终结论必须由人负责。

---

# 第十五部分：行为面试题库

### 1. 你如何推动质量改进？

回答框架：

```text
问题证据
→ 影响范围
→ 分层方案
→ 实施动作
→ 结果
→ 沉淀
```

### 2. 你和开发意见不一致怎么办？

> 先用需求和证据对齐，不先争个人对错。通过日志、接口响应、页面截图和复现步骤把事实固定下来，产品预期不清时邀请产品一起确认。

### 3. 你漏测过吗？

> 有过教训。我会先处理影响和止损，再复盘需求、风险、用例、自动化和监控缺口，补上可复现用例，避免同类问题再次发生。

### 4. 时间不够怎么办？

> 先收敛最高风险路径和变更范围，明确哪些必须验证、哪些只能带风险上线；同时记录未覆盖项和上线后的监控重点。

### 5. 你怎么带新人？

> 先讲业务和测试边界，再带一条完整 API/UI/Bug 流程；让新人自己写，我从断言、数据、清理和可诊断性上 review。

### 6. 你怎么做知识沉淀？

> 把环境、测试数据、常见问题、框架模板、失败排查和运行手册写成可执行文档，并通过 review 形成团队规则。

### 7. 你最大的不足？

> 我在 RTC 项目里更偏 SDK 功能、多端接入和质量数据分析，不是底层编解码或协议研发专家。我会明确边界，和研发协作定位底层问题。

---

# 第十六部分：英文面试模板

## 1. 60 秒英文自我介绍

```text
Hello, my name is Wang Yu.
I have 16 years of software testing experience and nearly 8 years of experience in cross-platform test development and automation.
I have built Python and pytest-based API/UI frameworks covering approximately 150 APIs and 2,000 test items.
I have experience with Docker, Jenkins, GitHub Actions, Allure, test data management and multi-platform testing.
I also participated in an RTC project, focusing on SDK functional testing, multi-platform integration and quality data analysis.
I use AI tools to assist with code understanding, test design and defect analysis, but all results are reviewed and validated by engineers and deterministic tests.
```

## 2. Bug report

```text
Title:
Environment:
Preconditions:
Steps to reproduce:
Expected result:
Actual result:
Evidence:
Impact:
```

## 3. Test report

```text
Test scope:
Test strategy:
Environment:
Test results:
Defects and risks:
Automation status:
Release recommendation:
```

---

# 第十七部分：面试问题总表

## 一、简历和动机

1. 请做自我介绍。
2. 为什么考虑这个机会？
3. 为什么选择西门子？
4. 为什么认为自己适合这个岗位？
5. 你作为测试负责人具体负责什么？
6. 管理过多少人？
7. 你最大的优势是什么？
8. 你最大的不足是什么？
9. 未来三到五年的规划？
10. 英语书面沟通能力如何？

## 二、测试理论

1. 单元、集成、系统、验收测试区别？
2. 功能、性能、稳定性、兼容性测试区别？
3. 如何做测试计划？
4. 如何做风险分析？
5. 如何判断版本可以上线？
6. Bug 生命周期怎么管理？
7. 如何设计测试用例？
8. 如何衡量测试覆盖率？
9. 如何做回归测试？
10. 漏测后怎么处理？

## 三、Python

1. list、dict、set 怎么选？
2. 可变默认参数有什么坑？
3. 浅拷贝和深拷贝？
4. `is` 和 `==`？
5. 闭包是什么？
6. 装饰器怎么写？
7. 上下文管理器怎么工作？
8. 异常链怎么保留？
9. dataclass 和 Pydantic 怎么选？
10. 生成器为什么适合日志？
11. 线程、进程、协程区别？
12. requests 和 httpx 区别？

## 四、pytest 和框架

1. fixture 是什么？
2. scope 怎么选？
3. conftest 怎么管理？
4. hook 适合做什么？
5. 参数化怎么设计？
6. marker 有什么用？
7. 如何做失败截图和日志？
8. 如何并行执行？
9. 如何设计框架分层？
10. 如何测试框架本身？

## 五、API

1. token 生命周期怎么设计？
2. 4xx/5xx 如何处理？
3. 网络异常和业务异常怎么区分？
4. Mock 和 Stub 区别？
5. MockTransport 怎么工作？
6. JSON Schema 契约测什么？
7. 如何做数据隔离？
8. 如何处理测试数据清理？
9. 如何选择测试 HTTP 库？
10. 如何设计重试策略？

## 六、UI 和多端

1. Page Object 解决什么问题？
2. 为什么不使用 sleep？
3. UI 失败怎么定位？
4. Appium、Selenium、XCUITest 区别？
5. 多端差异怎么测？
6. 跨端状态同步怎么测？
7. UI 自动化为什么比 API 少？
8. 并发 UI 和重连怎么测？

## 七、CI/CD、Docker 和性能

1. Docker 在测试中解决什么？
2. CI 流水线怎么设计？
3. Jenkins 和 GitHub Actions 区别？
4. secret 和 artifact 怎么管理？
5. 质量门禁怎么设置？
6. 负载、压力、峰值、耐久区别？
7. P95 和错误率怎么解释？
8. 如何定位性能瓶颈？

## 八、RTC、AI 和行为

1. RTC 项目你具体做了什么？
2. 你懂 WebRTC 协议吗？
3. AI 在哪些环节使用？
4. 如何防止 AI 写错或泄密？
5. AI 是否能替代测试人员？
6. 讲一次质量改进。
7. 讲一次开发分歧。
8. 讲一次紧急版本或漏测。
9. 你如何带新人或沉淀知识？

---

# 第十八部分：面试回答检查表

每个回答都应该满足：

- 先给结论。
- 不超过 2 分钟。
- 有项目证据。
- 有技术取舍。
- 有不夸大边界。
- 能接受追问。

### 项目问题

```text
痛点 -> 方案 -> 分层 -> 结果 -> 取舍
```

### 技术问题

```text
定义 -> 项目使用 -> 原因 -> 限制
```

### 行为问题

```text
场景 -> 责任 -> 行动 -> 结果 -> 反思
```

### 不熟技术

```text
真实边界 -> 已做的部分 -> 协作方式 -> 学习计划
```

---

# 第十九部分：全真模拟与评分

## 60 分钟模拟

```text
0-5 分钟：自我介绍
5-15 分钟：框架和 Python
15-25 分钟：API 和 UI
25-35 分钟：CI/CD、Docker、性能
35-45 分钟：RTC、AI、测试负责人
45-55 分钟：行为面试
55-60 分钟：英文和反问
```

## 评分表

| 维度 | 1 分 | 3 分 | 5 分 |
|---|---|---|---|
| 自我介绍 | 工具堆砌 | 经历清楚 | 主线清楚、有证据 |
| Python | 只会语法 | 能写小工具 | 能讲类型、异常和并发 |
| 框架 | 会用 pytest | 能讲分层 | 能讲复用、数据和治理 |
| API | 会发请求 | 会断言和鉴权 | 会讲生命周期、契约和异常 |
| UI | 会定位 | 会 POM 和等待 | 会讲多端、稳定性和排查 |
| CI/CD | 知道工具 | 能画流水线 | 能讲 secret、artifact、gate |
| 质量 | 会提 Bug | 会做风险判断 | 能讲版本准入和复盘 |
| RTC | 过度声称 | 能讲数据分析 | 边界清楚、证据可信 |
| AI | 工具崇拜 | 能讲辅助 | 能讲验证、安全和责任 |
| 行为 | 泛泛而谈 | STAR 完整 | 有反思和可复用改进 |

---

# 第二十部分：面试前最终清单

- [ ] 电话号码和邮箱正确。
- [ ] 150 个 API、2000 个测试项口径明确。
- [ ] 确认公司项目实际使用 Requests 还是 httpx。
- [ ] 确认 Jenkins 和 GitHub Actions 的真实使用范围。
- [ ] 能讲清 API/UI 自动化框架分层。
- [ ] 能讲清一个真实缺陷定位案例。
- [ ] 能讲清 Docker 和 CI 流水线。
- [ ] 能讲清单元、集成、系统、性能测试区别。
- [ ] 能讲清 RTC 数据工作边界。
- [ ] 能讲清 AI 的使用和验证边界。
- [ ] 能回答为什么 API 多、UI 少。
- [ ] 能回答如何判断版本可以上线。
- [ ] 准备 5 个 STAR 行为故事。
- [ ] 准备英文自我介绍和英文 Bug 报告。
- [ ] 准备 3 个反问面试官的问题。

---

# 第二十一部分：西门子工业领域专项准备

## 1. 先确定自己的真实立场

你没有传统工业控制或工业设备研发的直接背景，因此不要虚构工业领域经验。

正确表述：

> 我没有在传统工业自动化或工业设备研发岗位的长期经历，但我做过复杂的多端协作、SDK、实时音视频和跨平台系统，这些系统的链路、异常恢复、版本回归、可追溯性和稳定性要求与工业软件有相通之处。测试方法、Python 自动化框架、CI/CD 和问题定位能力可以迁移，行业知识我会按具体业务快速补齐。

错误表述：

> 我有很多工业领域经验。
> 我熟悉 PLC、工业协议、硬件控制和 OT 系统。

除非你确实做过这些，否则不要声称。

## 2. 工业软件质量通常关注什么

面试中可围绕以下可迁移能力回答：

### 安全与可靠性

关注：

- 异常处理。
- 失败恢复。
- 数据一致性。
- 边界条件。
- 长时间运行稳定性。
- 对高风险操作的保护。

回答：

> 我会先识别高风险路径和不可逆操作，再设计正向、负向、恢复和长时间运行场景。自动化负责可重复的回归和证据，手工保留探索性和高风险场景。

### 可追溯性

关注：

- 需求到用例的关联。
- Bug 到版本的关联。
- 测试结果到构建和环境的关联。
- 变更影响。
- 日志和报告留存。

回答：

> 每个测试结果应能追踪到版本、环境、用例、请求、日志和缺陷。测试报告不是只给一个通过率，而要能回答“哪个版本、哪个环境、哪个需求、什么证据”。

### 长生命周期和兼容性

关注：

- 旧版本兼容。
- 配置兼容。
- 数据格式兼容。
- 升级和回滚。
- 长期维护的自动化稳定性。

回答：

> 工业软件往往生命周期长，我会把兼容性和升级/回滚纳入回归，不只验证新功能。自动化框架也要考虑长期维护，避免把定位器、账号和接口细节散落在测试中。

### 变更管理和回归

关注：

- 变更范围。
- 影响分析。
- 回归优先级。
- 风险记录。
- 发布门禁。

回答：

> 我不会每次提交都盲目跑全部测试。会根据变更和历史风险选择最小测试集，发布前跑完整回归；关键 smoke、接口回归、契约和关键 E2E 作为质量门禁，未覆盖风险需要明确记录。

### 英文文档

准备：

- 英文 Bug 报告。
- 英文测试计划。
- 英文测试报告。
- 英文邮件和会议纪要。

回答：

> 我可以把测试范围、步骤、预期、实际结果、证据、风险和发布建议用结构化英文写清楚，避免口语化和模糊描述。

## 3. 工业领域常见追问与回答

### 没有工业经验，为什么录用你？

> 工业领域业务知识需要学习，但测试开发的核心能力是通用的：需求评审、风险分析、自动化框架、接口测试、UI 测试、CI/CD、缺陷分析和质量判断。我有复杂的多端、SDK、实时协作和质量数据经验，能够把这些方法迁移到工业软件，并愿意快速补齐业务和领域术语。

### 你怎么保证高风险系统的质量？

> 先按影响和失败概率识别高风险路径；高风险操作使用手工、API、UI、E2E 和专项测试多层验证；对不可逆操作设计隔离、回滚和监控；失败时保留完整证据。

### 你怎么做需求到测试的追踪？

> 我会把需求拆成可验证的行为和风险点，用例记录需求/场景 ID，自动化报告保留版本、环境和执行结果；缺陷关联构建和用例，回归时能知道影响范围。

### 你怎么处理旧版本兼容？

> 保留版本兼容矩阵，区分服务端兼容、客户端兼容、配置兼容和数据格式兼容；升级和回滚都需要回归，不只看新版本功能。

### 你怎么提出可测试性建议？

> 在设计评审时提前看接口契约、错误码、日志、trace、稳定定位、测试数据创建和清理、healthcheck、依赖隔离和回滚。若只能靠猜、靠共享数据或靠人工操作，我会在开发前提出改造建议。

### 你怎么写英文缺陷报告？

> 使用固定结构：环境、版本、前置条件、步骤、预期、实际、证据、影响、严重级和负责人。描述事实，不混入未经证实的判断。

## 4. 准备一个真实工业迁移回答

> 我在复杂多端和 RTC 项目中处理过长链路、状态同步、弱网恢复、SDK 生命周期和质量指标。虽然没有直接做过工业设备，但这些经验让我熟悉“复杂依赖、稳定性优先、结果可追溯”的工作方式。我不会假装懂工业业务，但会先学产品和风险边界，再用自动化、回归和问题分析把质量责任接起来。

---

# 最后：一句话主线

> 我是一个能够从需求、风险和质量结果出发设计测试的测试开发工程师。我能够使用 Python/pytest 建设可维护的自动化框架，把测试接入 Docker 和 CI/CD，通过日志、接口、数据和报告定位问题；我明确 RTC 数据工作的边界，也把 AI 当作提高效率的辅助工具，而不是替代测试判断的手段。
