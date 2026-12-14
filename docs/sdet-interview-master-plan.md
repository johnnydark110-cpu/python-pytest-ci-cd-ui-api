# 高级测试开发 / SDET 面试应对计划与学习资料

## 使用说明

本文针对当前简历和“高级测试开发 / 自动化测试框架”岗位 JD 整理，目标不是让你背逐字稿，而是让你形成一套稳定的回答结构：

```text
先给结论
-> 说明项目背景
-> 说明自己做了什么
-> 解释技术和取舍
-> 给出结果和证据
```

本计划覆盖：

- 自我介绍和求职动机。
- 简历项目讲述。
- Python 开发能力。
- pytest 和自动化框架。
- API、UI、多端和 SDK 测试。
- Docker、Jenkins、GitHub Actions 和 CI/CD。
- 测试理论、性能测试和缺陷分析。
- RTC 质量数据。
- AI 辅助测试。
- 行为面试和英文表达。
- 学习资料、练习任务和 14 天计划。

---

# 第一部分：JD 与候选人定位

## 1. JD 核心要求

这份岗位主要要求：

```text
3 年以上自动化测试和框架开发经验
5 年以上软件测试经验
Python 编程能力和良好代码风格
至少熟悉一种主流自动化框架
Docker、CI/CD、Jenkins/GitLab CI/Azure DevOps
单元、集成、系统、功能、性能等测试类型
自动化集成到持续交付流程
缺陷分析、问题定位和开发协作
需求评审、设计评审和可测试性建议
测试计划、测试报告和测试文档
英文书面能力
工业领域经验优先
```

## 2. 你的匹配点

可以直接支撑：

- 16 年软件测试经验，满足 5 年以上要求。
- 近 8 年跨平台测试和自动化，满足 3 年以上自动化要求。
- Python + pytest API/UI 自动化框架。
- 约 150 个 API、约 2000 个自动化测试项。
- Docker、GitHub Actions、Jenkins 和 Allure。
- 需求、测试策略、用例、Bug、回归和上线评估。
- 多端客户端、Web、SDK 和 RTC 质量数据。
- Codex/Claude Code 辅助研发的实践。

## 3. 需要补强的部分

- 性能测试的系统化知识。
- GitLab CI 和 Azure DevOps 的基本概念。
- Python 深层问题和代码白板题。
- 英文书面表达和技术自我介绍。
- 工业领域业务知识。
- RTC 底层技术只准备边界，不把数据分析说成协议研发。

## 4. 你的面试主线

整场面试要围绕：

> 我是一个能从需求、风险和质量结果出发的测试开发。我能用 Python 建设可维护的自动化框架，把测试接入 CI/CD，使用数据和日志定位问题，并在复杂多端场景中做质量判断。AI 是工具，RTC 数据是我的项目背景，不是我替代测试判断的理由。

---

# 第二部分：自我介绍

## 1. 30 秒版本

> 面试官您好，我叫汪宇，有 16 年软件测试经验，近 8 年主要做跨平台测试开发和自动化。我的工作从需求评审、测试计划、风险分析和用例设计开始，覆盖手工功能测试、API/UI 自动化、Bug 跟踪、回归和上线前质量评估。技术方面主要使用 Python、pytest、Requests、Docker、GitHub Actions/Jenkins 和 Allure，做过 Windows、macOS、Web、Android、iOS 多端测试。近几年也参与 RTC 项目的质量数据采集、清洗和报告分析。AI 主要辅助读代码、整理测试场景和写脚本草稿，最终结果仍靠人工判断和实际测试确认。

## 2. 2 分钟版本

> 我有 16 年一线测试经验，近 8 年主要聚焦测试开发和自动化。现在主要参与多端企业协作、Web/SDK 和 RTC 项目的质量保障，工作范围包括需求评审、测试策略、风险分析、用例设计、手工功能测试、API/UI 自动化、Bug 跟踪、回归和版本上线前评估。

> 自动化方面，我参与过 Python + pytest 的 API/UI 一体化框架建设，项目覆盖约 150 个 API、约 2000 个自动化测试项。框架按 Client、Service、Page Object、Fixture/Hook、测试数据和报告层拆分。API 测试覆盖业务规则、异常、权限和鉴权；UI 测试相对少，放在关键用户流程和跨层场景上。测试环境用 Docker 固化，CI 接入过 GitHub Actions 和 Jenkins，报告统一到 Allure。

> 多端方面，我做过 Windows、macOS、Web、Android、iOS 的功能测试和测试策略。WorksIris 项目里负责 SDK 基础功能、多端接入和测试矩阵，也参与 RTC 音视频质量、网络稳定性相关指标的采集、清洗、基线对比和报告分析。我不是底层编解码或协议研发专家，但能从测试数据和版本质量角度支持定位。

> AI 方面，我会用 Codex、Claude Code 辅助阅读代码、分析调用链、梳理测试场景、调整 Docker/CI 脚本和初步分析 Bug。我的原则是 AI 生成的内容必须经过人工 review、静态检查和实际测试验证。

## 3. 面试官追问“为什么适合这个岗位”

回答：

> 这个岗位需要三件事：Python 自动化框架、CI/CD 工程化、测试分析和质量判断。我的经验正好覆盖这三点。我既能写框架和脚本，也能参与需求、风险、用例和版本判断；既能做 API 自动化，也有多端 UI 和 SDK 测试背景；还做过 Docker、CI 和 Allure 报告。我不是只会执行用例的人，也不把 AI 当成替代测试判断的工具。

---

# 第三部分：项目故事库

## 项目故事一：API/UI 自动化框架

### 回答方式

```text
痛点
-> 目标
-> 分层
-> 关键实现
-> 结果
-> 取舍
```

### 参考讲述

> 项目接口较多，手工回归成本高，而且每个人写脚本时容易重复处理 token、URL、请求头和断言。我参与建设了 Python + pytest 的 API/UI 一体化框架。

> 框架按 Client、Service、Page Object、Fixture/Hook、测试数据和断言层拆分。Client 负责请求、超时、日志和基础异常；Service 负责业务接口和鉴权；Page Object 负责页面操作；Fixture 负责用户、token、浏览器和数据生命周期；报告层统一 Allure 和失败证据。

> 项目覆盖约 150 个 API 和约 2000 个自动化测试项。API 负责业务规则、异常、权限和参数组合，UI 主要覆盖关键用户路径。测试环境用 Docker，CI 用 GitHub Actions/Jenkins，失败时保留请求响应和报告。

### 追问：为什么 API 多、UI 少？

> API 执行快、稳定性高、适合广覆盖；UI 维护成本高、执行慢，适合关键用户路径和跨层验证。我把大量规则放在 API 层，把 UI 自动化留给登录、协作和关键 E2E，不追求把所有手工用例变成 UI 自动化。

### 追问：2000 个测试项怎么统计？

> 150 是接口数量，2000 是 pytest 测试项，包含参数化展开。大部分是 API 测试，UI 只覆盖核心路径。面试前要确认公司内部到底是按测试函数还是按参数化后的测试项统计，不能临场改口。

### 追问：框架最难的部分？

> 不是发出请求，而是鉴权生命周期、多端状态、数据隔离、失败取证和 CI 稳定性。这些不处理好，用例越多维护成本越高。

### 追问：怎么证明可维护？

> 接口和页面变化时改 Service/Page Object，不扫全量测试；用户、token 和数据由 fixture 统一准备和清理；失败时有统一日志、请求响应和报告；新增同类场景可以复用分层。

## 项目故事二：OneApp/WorksON 多端

### 参考讲述

> OneApp/WorksON 覆盖 Windows、macOS、Web、Android 和 iOS，业务包括登录鉴权、会议、音视频、屏幕共享、弱网重连和多端联动。我负责多端测试策略、功能测试、API/UI 自动化和 CI/CD。

> 多端测试不是把同一组用例在五个平台各跑一遍，而是先梳理业务链路和状态同步，再验证一个端发起后其他端是否一致、断线恢复后是否正确、不同平台对窗口、权限、通知和媒体处理是否一致。

### 追问：五端差异怎么测？

- Windows/macOS：窗口、进程、系统权限、通知、多窗口。
- Web：浏览器兼容、缓存、Cookie、刷新、请求。
- Android/iOS：设备权限、前后台、生命周期、网络切换、真机差异。

### 追问：跨端状态怎么定位？

> 先确认发起端、服务端和接收端链路，再检查接口返回、推送、客户端状态和 UI 展示；固定账号、网络和前置数据，缩小最小复现步骤。

## 项目故事三：WorksIris 和 RTC 数据

### 必须坚持的边界

```text
SDK 基础功能和多端接入：我负责测试
RTC 音视频质量和网络稳定性数据：我参与采集、清洗、基线对比和报告
编解码、传输协议、弱网算法：不是我的主要研发职责
```

### 参考讲述

> WorksIris 是实时音视频 SDK。我负责 SDK 基础功能、多端接入和测试矩阵验证，同时参与音视频质量和网络稳定性相关指标的采集、清洗、基线对比和质量报告分析。

> 我主要从测试质量角度工作，不是做底层编解码或网络协议研发。我会把不同版本、设备和网络场景的数据按统一口径整理，处理缺失和异常，和基线比较，再为回归评估和问题定位提供依据。

### 追问：你具体懂 WebRTC 吗？

> 我了解 RTC 项目测试和质量数据相关部分，但不是 RTP/RTCP、SDP、ICE 或音视频算法专家。具体底层问题会和 SDK/研发同学一起定位，我负责测试场景、数据和复现证据。

## 项目故事四：Teamboard

### 参考讲述

> Teamboard 是实时协作白板 SaaS，涉及 Board、Member、Team API，以及事件同步、并发、重连、权限、Undo/Redo 和课堂联动。我负责 API、多端协同测试、Web UI/API 自动化和 CI/CD。

### 追问：并发和重连怎么测？

- 多用户、多端同时编辑、移动或删除。
- 验证事件顺序、最终状态和冲突处理。
- 断网、恢复、重复消息和超时。
- 撤销/重做和操作栈恢复。

## 项目故事五：Notice Tool/Biz Tool

### 参考讲述

> Notice Tool/Biz Tool 是多品牌、多语言公告与配置平台，链路包括管理端、API、Scheduler、MQTT、客户端、DeepLink 和 URL Map。我负责版本规则、调度投递、取消/重发、去重、数据锁和跨端路由测试，也做 Web UI/API 自动化和发布回归。

### 追问：重复投递怎么测？

> 检查去重键和幂等、重复调度、取消后重发、延迟投递、MQTT 消费和客户端展示；结合消息 ID、时间和消费日志定位。

---

# 第四部分：Python 开发面试

## 4.1 Python 必须掌握的总览

```text
语法和数据结构
函数、闭包、装饰器
异常和上下文管理器
OOP、组合、类型注解
迭代器、生成器
文件、JSON、YAML、日志
线程、进程、协程
requests/httpx
测试代码质量
```

## 4.2 高频问题与答案

### Q1：列表、元组、字典、集合怎么选？

回答：

> 列表适合有序可变数据；元组适合固定的结构化数据；字典适合键值查询；集合适合去重和成员判断。测试数据需要频繁查找时优先字典或集合，需要顺序执行时用列表。

### Q2：可变默认参数有什么坑？

回答：

> 默认参数在函数定义时只求值一次，列表等可变默认值会被多次调用共享，导致状态污染。应使用 `None`，在函数内部创建新对象。

### Q3：闭包是什么？

回答：

> 内层函数引用外层变量，外层函数返回后内层函数仍能访问这些变量。项目里的 validator 通过闭包捕获 api_client，就是典型的依赖注入。

### Q4：装饰器是什么？

回答：

> 接收函数并返回包装函数，可以在不修改业务函数的前提下增加日志、计时、重试、步骤记录。Allure step 和重试逻辑都适合用装饰器。

### Q5：上下文管理器怎么工作？

回答：

> 通过 `__enter__` 和 `__exit__` 管理资源，或者使用 `contextlib.contextmanager`。适合 HTTP Client、浏览器、文件和临时环境，异常时也能执行清理。

### Q6：异常链怎么保留？

回答：

> 使用 `raise NewError(...) from exc` 保留原始原因，便于日志和堆栈定位。框架异常不能吞掉底层错误。

### Q7：dataclass 和 Pydantic 怎么选？

回答：

> 内部简单数据模型用 dataclass；外部配置、请求参数和响应使用 Pydantic 做类型转换、校验和未知字段控制。

### Q8：Protocol 有什么用？

回答：

> 用结构化类型定义接口，降低对具体类的依赖。测试替身只要实现需要的方法即可，不必为了 Mock 强制继承具体服务。

### Q9：生成器为什么适合处理日志？

回答：

> 生成器惰性产出数据，不需要一次把所有日志读入内存，适合大文件和流式统计。

### Q10：`is` 和 `==` 的区别？

回答：

> `==` 比较值，`is` 比较对象身份。判断空值通常用 `is None`。

### Q11：深拷贝和浅拷贝？

回答：

> 浅拷贝只复制最外层，嵌套对象共享；深拷贝递归复制。测试请求体、配置和用例数据时要注意共享状态。

### Q12：`*args` 和 `**kwargs` 有什么用？

回答：

> 用于接收任意位置参数和关键字参数，适合包装函数和通用客户端，但接口公开时要控制边界，避免参数不可读。

### Q13：Python 线程和进程怎么选？

回答：

> 线程适合 I/O 等待，进程适合 CPU 密集和隔离，协程适合大量异步 I/O。xdist 使用多进程隔离测试。

### Q14：GIL 是什么？

回答：

> CPython 中同一进程通常只有一个线程执行 Python 字节码，但 I/O 等待时会释放，因此线程仍适合 I/O；CPU 密集任务通常用多进程。

### Q15：`async` 和 `await` 是什么？

回答：

> `async def` 定义协程，`await` 等待异步 I/O，不阻塞事件循环。异步适合大量网络等待，不等于多进程测试并行。

### Q16：如何写一个重试装饰器？

回答：

> 用外层函数接收次数和异常类型，内层包装原函数，在循环中捕获指定异常，最后一次重新抛出，并使用 `functools.wraps` 保留元数据。

### Q17：如何设计日志脱敏？

回答：

> 写入日志和报告前递归处理 dict/list/tuple，把 token、password、Authorization、Cookie 等敏感字段替换为固定占位符；日志、附件和 AI 上下文使用同一套规则。

### Q18：如何设计类型安全配置？

回答：

> 使用 Pydantic Settings 读取 YAML 和环境变量，限制字段类型和值域，拒绝未知字段；环境变量覆盖 YAML，默认值最后作为兜底。

### Q19：如何调试一个偶现问题？

回答：

> 固定版本、环境、账号、数据和网络，保留日志、请求响应、trace、截图和异常；先缩小复现路径，再判断环境、产品还是测试代码问题，不先盲目重跑。

### Q20：如何写可维护的 Python 工具？

回答：

> 明确入口和依赖，业务逻辑拆函数，资源用上下文管理器，公共模型用 dataclass/Pydantic，异常分层，日志可诊断，关键逻辑有单元测试，最后接入静态检查和 CI。

---

# 第五部分：pytest 与框架开发

## 高频问题

### Q1：fixture 是什么？

> pytest 通过 fixture 完成依赖注入和生命周期管理，负责 setup/teardown，可以用来创建环境、客户端、用户、token、浏览器和测试数据。

### Q2：session 和 function scope 怎么选？

> 昂贵且可复用的资源用 session，例如 Settings、HTTP Client、浏览器进程；有状态且会污染测试的资源用 function，例如浏览器上下文、用户、session、临时订单。

### Q3：conftest.py 是什么？

> 共享 fixture、hook 和命令行参数的入口。修改 conftest 影响范围大，需要专项和完整回归。

### Q4：hook 和 fixture 有什么区别？

> fixture 负责资源生命周期，hook 负责介入 pytest 收集、执行、报告和会话阶段。

### Q5：如何做失败取证？

> 在 `pytest_runtest_makereport` 中读取失败异常和当前请求历史，附加 trace、请求、响应、截图、日志和失败分类。

### Q6：参数化和工厂如何配合？

> 参数化负责描述场景；工厂负责生成运行时合法数据。负向场景先造合法基线，再覆盖非法字段。

### Q7：marker 怎么用？

> 用 marker 表示 smoke、regression、serial、known_flaky，并启用 strict markers。marker 只是执行策略，不是替代测试断言。

### Q8：如何并行？

> API 测试通过唯一用户、唯一业务数据、独立 fixture 并行；关键 UI/E2E 和共享状态场景标记 serial。不要用同一个共享业务对象并行写。

### Q9：如何设计失败重试？

> 只重试明确的传输异常、网络抖动和短暂环境错误；断言失败、权限失败和产品错误不重试。重试后通过也要记录 flaky。

### Q10：如何测试框架本身？

> 给 APIClient、配置、token、schema、熔断和报告分析写不依赖真实服务的单元测试；核心行为用 MockTransport、Stub 和临时文件验证。

---

# 第六部分：API 自动化

### Q1：API 测试框架如何分层？

```text
Client：HTTP、超时、header、异常、日志
Service：路径、payload、鉴权
Test：业务场景和断言
Fixture：环境、用户、token、数据
Report：Allure、JUnit、失败证据
```

### Q2：requests 和 httpx 怎么选？

> requests 适合已有同步项目；httpx 支持同步/异步和 MockTransport，适合需要异步或网络层替换的项目。选型看现有代码、团队和迁移成本，不为了换库而换库。

### Q3：token 怎么管理？

> 登录或注册获得 token，请求带 Bearer；缓存后验证有效性，失效刷新；测试结束删除 session 和用户。token 不能写入日志、Allure 或 AI prompt。

### Q4：4xx/5xx 怎么处理？

> 4xx/5xx 是 HTTP 响应，通常保留给测试断言；连接拒绝、DNS 失败、超时才是传输错误。负向业务测试不能因为非 2xx 被框架直接吞掉。

### Q5：契约测试测什么？

> 验证响应字段、类型、必填项、枚举和额外字段，发现接口结构破坏；业务值、权限和数据库侧事实由其他测试覆盖。

### Q6：Mock 和 Stub 的区别？

> Stub 提供可控返回结果；Mock 记录调用次数和参数，用于验证交互契约；MockTransport 替换 HTTP 传输层，不访问真实网络。

### Q7：如何做测试数据隔离？

> 唯一用户名/标题，API 创建，fixture 管理，teardown 删除并验证不存在；并行 worker 不共享业务对象。

### Q8：如何定位接口失败？

> 看状态码、响应体、请求参数、headers、trace、服务日志和版本差异；先区分环境、数据和产品断言，再做最小复现。

### Q9：如何做契约和业务测试的分工？

> 契约保证接口形状稳定，业务测试保证行为正确，数据库测试保证持久化事实，E2E 保证跨层用户旅程。

---

# 第七部分：UI 与多端自动化

### Q1：Page Object 是什么？

> 把页面定位、等待和动作封装，测试只描述业务行为；页面变化时修改页面对象，减少测试扩散。

### Q2：为什么不用固定 sleep？

> 固定等待慢且不稳定，应等待明确状态：元素可见、可编辑、文本出现、请求完成或页面跳转。

### Q3：UI 失败怎么定位？

> 看截图、URL、定位、等待条件、控制台、接口请求、权限和数据；先判断页面变化还是产品问题，不能先盲目重跑。

### Q4：Selenium、Appium、XCUITest 的区别？

> Selenium 偏 Web；Appium 偏移动端；XCUITest 是 Apple 平台的 UI 测试框架。选择取决于平台、设备、维护成本和团队能力。

### Q5：多端测试重点是什么？

> 窗口、进程、系统权限、前后台、网络切换、设备差异、缓存、页面状态和跨端数据一致性。

### Q6：UI 自动化为什么少？

> API 覆盖广、运行快、稳定；UI 维护成本高，适合核心用户路径和跨层集成。按风险分层比按数量更有意义。

### Q7：如何测试并发的 UI 协作？

> 多用户或多 BrowserContext 同时操作，验证事件顺序、最终状态、冲突处理、断线恢复和重复消息。

---

# 第八部分：Docker 与 CI/CD

### Q1：Docker 在测试中解决什么？

> 固定 Python、浏览器、系统依赖和服务版本，避免本地/CI 环境漂移；测试、报告和日志通过挂载或 artifact 输出。

### Q2：画一条 CI 流水线

```text
Checkout
-> lint / unit
-> build image
-> deploy test environment
-> healthcheck
-> API smoke/regression
-> key UI/E2E
-> Allure/JUnit artifact
-> notify
-> gate/release
```

### Q3：如何设计质量门禁？

> 关键 smoke、API 回归、合同测试和关键 E2E 通过；已知风险有 owner 和期限；报告可下载；失败不会靠无限重试隐藏。

### Q4：Jenkins 和 GitHub Actions 怎么选？

> Jenkins 适合内网和复杂自定义；GitHub Actions 与代码仓库结合紧密；核心设计都是触发、runner、secret、cache、artifact、gate 和通知。

### Q5：如何保护 secret？

> secret manager 或 CI secret，不写代码和镜像；日志、报告、截图和 AI 上下文脱敏；生产只读身份和普通测试账号隔离。

---

# 第九部分：测试理论、性能和缺陷分析

### Q1：单元、集成、系统测试区别？

> 单元验证最小代码单元；集成验证服务、数据库、HTTP 和依赖；系统验证完整业务和系统行为；E2E 只保留关键用户路径。

### Q2：如何设计测试策略？

> 先看需求、用户路径和风险，再决定手工、API、UI、专项和自动化各覆盖哪一层，最后定义环境、数据、回归和上线门槛。

### Q3：如何判断版本可上线？

> 核心流程通过，关键缺陷关闭或有风险接受，回归覆盖变更影响，自动化 smoke/E2E 通过，性能和稳定性无明显退化，已知问题、监控和回滚明确。

### Q4：Bug 生命周期怎么管理？

> 发现、复现、证据、提交、定级、修复、回归、关闭；回归同时验证原问题和影响面。

### Q5：性能测试有哪些类型？

> 负载、压力、峰值、稳定性/耐久；关注并发、RPS/TPS、P95/P99 延迟、错误率和资源消耗。

### Q6：性能测试怎么做？

```text
业务模型
-> 核心链路
-> 并发/到达率
-> 独立数据
-> 基线和阈值
-> 执行
-> 应用/系统资源
-> 瓶颈和报告
```

### Q7：如何区分环境失败和产品失败？

> 先看请求是否获得响应、服务健康、网络和依赖；断言失败再看产品预期、契约、数据和版本差异。不要把所有失败归为产品。

---

# 第十部分：RTC 的真实边界

## 1. 你说什么

> 我负责 SDK 基础功能、多端接入和测试矩阵；参与 RTC 音视频质量、网络稳定性指标的采集、清洗、基线对比和报告分析。底层编解码、协议和算法不是我的主要方向。

## 2. 被问到具体指标

只能列真实做过的指标。可以用：

> 具体指标以项目定义为准，我负责采集、清洗、版本基线对比和报告分析。

## 3. 被问到 RTP/RTCP/SDP/ICE

> 这些不是我主要的研发职责。我会从质量问题、数据、复现和版本变化提供证据，复杂协议问题会和 SDK/研发共同定位。

## 4. 被问到指标变差

> 先确认环境、设备和数据口径可比，再看异常是否集中在平台、网络或版本，结合日志和复现判断，不只看一个指标。

---

# 第十一部分：AI 辅助测试

## 1. AI 使用环节

```text
读代码
分析调用链和影响面
梳理测试场景
起草测试脚本
调整 Docker/CI 配置
初步分析日志和 Bug
整理 Jira/Wiki
```

## 2. 如何避免 AI 错误

```text
人工 review
静态检查
小范围执行
专项测试
完整回归
检查数据清理和安全边界
```

## 3. 如何保护数据

> 不发送 token、Cookie、密码、生产数据；只提供最小上下文；日志和请求响应脱敏；AI 不直接操作生产权限。

## 4. AI 能否代替测试人员

> 不能。AI 能减少重复工作，但测试预期、风险判断、数据清理和上线责任仍由人承担。

---

# 第十二部分：行为面试

### Q1：讲一次推动质量改进

用 STAR：

```text
S：什么版本和问题
T：你负责什么
A：如何分析、分层、自动化、推动修复
R：结果和沉淀
```

### Q2：讲一次和开发分歧

> 先回到需求、契约和用户影响，用日志、请求响应、截图和复现步骤说明；产品预期不清时请产品确认。

### Q3：紧急版本怎么测？

> 收敛变更范围和最高风险，验证核心路径、相关回归、回滚和监控；无法覆盖的范围形成风险记录。

### Q4：漏测怎么办？

> 先止损和确认影响，再复盘需求、风险、用例和自动化缺口，补回归和监控，不只写“下次注意”。

### Q5：带新人怎么做？

> 先让新人理解业务和测试边界，再走完整 API/UI/Bug 流程，最后从断言、数据、清理和可诊断性做 review。

---

# 第十三部分：必须学习的内容

## 1. Python 官方资料

- Python Tutorial：<https://docs.python.org/3/tutorial/>
- Data model：<https://docs.python.org/3/reference/datamodel.html>
- Typing：<https://docs.python.org/3/library/typing.html>
- Dataclasses：<https://docs.python.org/3/library/dataclasses.html>
- Contextlib：<https://docs.python.org/3/library/contextlib.html>
- Logging：<https://docs.python.org/3/library/logging.html>
- Concurrency：<https://docs.python.org/3/library/concurrency.html>
- Asyncio：<https://docs.python.org/3/library/asyncio.html>
- `concurrent.futures`：<https://docs.python.org/3/library/concurrent.futures.html>

学习方式：

1. 先读概念。
2. 自己写小例子。
3. 对照当前项目代码理解。
4. 能不看资料讲给别人听。

## 2. pytest 资料

- pytest 官方文档：<https://docs.pytest.org/en/stable/>
- Fixture：<https://docs.pytest.org/en/stable/how-to/fixtures.html>
- Parametrize：<https://docs.pytest.org/en/stable/how-to/parametrize.html>
- Hooks：<https://docs.pytest.org/en/stable/how-to/writing_hook_functions.html>
- Markers：<https://docs.pytest.org/en/stable/how-to/mark.html>
- pytest-xdist：<https://pytest-xdist.readthedocs.io/>

必须练：

- 写 session/function fixture。
- 写 teardown。
- 写参数化。
- 写 hook 失败附件。
- 用 marker 筛选。
- 让两个 worker 并行。

## 3. API 和契约

- httpx：<https://www.python-httpx.org/>
- requests：<https://requests.readthedocs.io/>
- JSON Schema：<https://json-schema.org/learn/>
- OpenAPI：<https://spec.openapis.org/oas/latest.html>

必须理解：

- HTTP 状态码。
- header、cookie、Bearer token。
- timeout、retry、连接池。
- 4xx/5xx 和传输异常。
- JSON Schema 契约。
- MockTransport。

## 4. UI 和多端

- Playwright Python：<https://playwright.dev/python/docs/intro>
- Selenium：<https://www.selenium.dev/documentation/>
- Appium：<https://appium.io/docs/en/latest/>
- XCUITest 概览：<https://developer.apple.com/documentation/xctest>

必须理解：

- DOM、定位器、显式等待。
- Page Object。
- BrowserContext 隔离。
- 截图、trace 和失败证据。
- Web、Windows/macOS、Android/iOS 差异。

## 5. CI/CD 和容器

- Docker：<https://docs.docker.com/>
- Docker Compose：<https://docs.docker.com/compose/>
- GitHub Actions：<https://docs.github.com/en/actions>
- Jenkins Pipeline：<https://www.jenkins.io/doc/book/pipeline/>
- GitLab CI：<https://docs.gitlab.com/ee/ci/>
- Azure Pipelines：<https://learn.microsoft.com/en-us/azure/devops/pipelines/>
- Kubernetes Job：<https://kubernetes.io/docs/concepts/workloads/controllers/job/>

必须会画：

```text
lint -> build -> deploy -> healthcheck -> tests -> report -> gate
```

## 6. 报告和可观测性

- Allure：<https://allurereport.org/docs/>
- JUnit XML 格式。
- 日志、trace、artifact、截图。
- 失败分类和 flaky 治理。

## 7. 性能测试

- JMeter：<https://jmeter.apache.org/usermanual/>
- Locust：<https://docs.locust.io/>
- k6：<https://grafana.com/docs/k6/latest/>

学习重点：

- 负载、压力、峰值和耐久。
- RPS/TPS、P95/P99、错误率、资源。
- 数据准备、基线、阈值、瓶颈。
- 不要把生产当压测环境。

## 8. 英文资料

准备：

- 英文自我介绍。
- 英文项目摘要。
- 英文 Bug 报告。
- 英文测试报告。

模板：

```text
Title:
Environment:
Steps to reproduce:
Expected result:
Actual result:
Evidence:
Impact:
```

---

# 第十四部分：14 天学习计划

## 第 1 天：JD 和简历对齐

- 整理 JD 关键词和对应经历。
- 确认 150 API、2000 测试项口径。
- 准备 30 秒、2 分钟自我介绍。
- 输出：一页 JD 对照表。

## 第 2 天：Python 基础

- 数据结构、可变对象、copy。
- `is` 和 `==`。
- 异常、上下文管理器。
- 输出：每题三句话答案。

## 第 3 天：Python 进阶

- 闭包、装饰器、生成器。
- dataclass、Protocol、类型注解。
- 输出：手写 retry 装饰器和上下文管理器。

## 第 4 天：并发和 HTTP

- 线程、进程、协程。
- requests/httpx、xdist。
- timeout、连接池、retry。
- 输出：画出一张同步/异步/xdist 对比图。

## 第 5 天：pytest

- fixture、scope、yield、hook。
- marker、参数化、失败报告。
- 输出：自己实现一个 fixture + hook 小例子。

## 第 6 天：API 框架

- Client、Service、Test、Fixture 分层。
- token 生命周期。
- MockTransport、契约测试。
- 输出：画框架调用链。

## 第 7 天：UI 和多端

- Page Object、显式等待。
- BrowserContext 隔离。
- 多端差异和跨端状态。
- 输出：讲清一个 UI 失败排查案例。

## 第 8 天：Docker 和 CI

- Dockerfile、Compose、镜像、volume。
- GitHub Actions/Jenkins。
- secret、artifact、cache、gate。
- 输出：画一条流水线。

## 第 9 天：测试理论

- 单元、集成、系统、验收。
- 功能、性能、稳定性、兼容。
- 测试计划、用例、报告。
- 输出：给一个需求设计测试策略。

## 第 10 天：性能和缺陷分析

- 性能指标和压测模型。
- 失败分类、根因分析、Bug 生命周期。
- 输出：写一个性能测试提纲。

## 第 11 天：RTC 和 AI

- 练 RTC 边界话术。
- 练 AI 使用、风险、数据保护。
- 输出：整理 10 个追问答案。

## 第 12 天：行为面试

- 质量改进、失败定位、开发分歧、紧急版本、漏测。
- 输出：准备 5 个真实 STAR 故事。

## 第 13 天：英文和模拟

- 一分钟英文自我介绍。
- 英文 Bug 报告。
- 45 分钟中文模拟。

## 第 14 天：全真复盘

- 只看自己的 Weak List。
- 练 30 秒开场和反问。
- 检查数字、库名、公司名和边界。

---

# 第十五部分：模拟面试评分表

| 维度 | 1 分 | 3 分 | 5 分 |
|---|---|---|---|
| 自我介绍 | 罗列工具 | 讲清经历 | 有主线、有证据 |
| Python | 只会语法 | 能讲设计 | 能讲边界和取舍 |
| 框架 | 只会使用 pytest | 能讲分层 | 能讲复用、隔离和治理 |
| API | 只讲发请求 | 能讲鉴权和断言 | 能讲生命周期、契约和异常 |
| UI | 只讲定位 | 能讲 POM 和等待 | 能讲多端、稳定性、失败排查 |
| CI/CD | 知道工具名 | 能画流水线 | 能讲 secret、artifact、gate |
| RTC | 过度声称 | 能讲数据分析 | 边界清楚、回答可信 |
| AI | 工具崇拜 | 能讲辅助 | 能讲验证、安全和责任 |
| 行为 | 泛泛而谈 | 有 STAR | 有反思和可复用改进 |

每次模拟后只选 2 个最低项补强。

---

# 第十六部分：面试前最终检查

- [ ] 电话和邮箱正确。
- [ ] 150 个 API 的统计口径明确。
- [ ] 2000 个测试项的口径明确。
- [ ] Requests 是公司实际使用。
- [ ] Jenkins/GitHub Actions 的实际范围明确。
- [ ] 能讲清 API/UI 自动化框架分层。
- [ ] 能讲清一个真实失败定位案例。
- [ ] 能讲清一个 CI/CD 流水线。
- [ ] 能讲清 RTC 的工作边界。
- [ ] 能讲清 AI 的使用和验证边界。
- [ ] 能回答为什么 API 多、UI 少。
- [ ] 能回答为什么版本可以上线。
- [ ] 能回答单元、集成、系统测试区别。
- [ ] 准备好英文自我介绍和 Bug 报告。
- [ ] 准备 3 个反问问题。

---

# 最终主线

面试时始终回到这句话：

> 我不是只会使用测试工具的工程师。我能够从需求、风险和质量结果出发设计测试，用 Python/pytest 建设可维护的自动化框架，把测试接入 Docker 和 CI/CD，并通过日志、接口、数据和报告定位问题。AI 提高我的效率，但不替代我的测试判断；RTC 方面我明确自己负责 SDK 功能和多端接入，参与质量数据分析，不冒充底层技术专家。

只要主线稳定，面试官看到的就会是一个完整的测试开发候选人，而不是“会用很多工具的人”。
