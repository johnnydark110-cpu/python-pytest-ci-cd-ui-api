# 自动化测试框架学习项目

这是一个从零搭建 UI/API 自动化测试框架的配套学习项目，包含：

- `app/`：本地可部署的前后端被测系统（订单管理系统）。
- `automation/`：自动化测试框架，将在阶段一开始逐步搭建。
- `docs/`：学习路径与项目记忆。

## 被测系统

订单管理系统提供用户注册、登录，以及订单的新增、查询、分页搜索、修改、删除，并包含完整的成功与失败场景，供 UI 和 API 自动化练习。

### 环境准备（首次）

项目使用 `uv` 管理依赖，被测系统运行在根目录的 `venv/` 虚拟环境中。

```powershell
# 1. 确认 uv 可用；如果提示找不到命令，重新打开终端再试
uv --version

# 2. 首次创建虚拟环境（已有 venv/ 时跳过）
uv venv venv --python 3.11

# 3. 安装锁定依赖
uv pip install --python venv\Scripts\python.exe -r requirements-dev.lock

# 4. 验证依赖
venv\Scripts\python.exe -c "import fastapi, uvicorn, httpx; print('依赖就绪')"
```

macOS / Linux 将第 3、4 步中的 `venv\Scripts\python.exe` 换成 `venv/bin/python` 即可。

依赖文件说明：

- `requirements-app.txt`：被测系统的运行时依赖。
- `requirements-dev.txt`：额外包含冒烟自测需要的 `httpx`。
- `requirements-dev.lock`：由 `uv` 生成的实际版本锁文件，安装时以它为准。

### 快速开始

Windows（PowerShell）：

```powershell
.\start.ps1
```

如果提示 “running scripts is disabled on this system”，说明当前 PowerShell 窗口的执行策略为 `Restricted`。在当前窗口执行：

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\start.ps1
```

`Process` 作用域只影响当前窗口，关闭窗口后自动恢复。

也可以一次性启动：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\start.ps1
```

如需让新开的普通 PowerShell 窗口都能直接运行本地脚本：

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

设置后关闭并重开终端。`RemoteSigned` 允许本地脚本运行，从网络下载的脚本仍需签名。

macOS / Linux：

```bash
./start.sh
```

启动后访问：

- 前端页面：<http://127.0.0.1:8000/>
- 接口文档（OpenAPI）：<http://127.0.0.1:8000/docs>

### 主要接口

- `POST /api/auth/register`：注册
- `POST /api/auth/login`：登录
- `GET /api/orders`：订单列表（支持 `page`、`page_size`、`q` 查询）
- `POST /api/orders`：新增订单
- `GET /api/orders/{id}`：订单详情
- `PUT /api/orders/{id}`：修改订单
- `DELETE /api/orders/{id}`：删除订单

受保护接口需要请求头 `Authorization: Bearer <token>`。

## 学习路径

详细的七阶段学习路线见 [docs/learning-path.md](docs/learning-path.md)，进度与记忆见 [docs/project-memory.md](docs/project-memory.md)。

## 运行与协作

- [自动化测试运行手册](docs/runbook.md)
- [自动化测试协作规范](docs/collaboration.md)
- [学习路径](docs/learning-path.md)
- [项目记忆](docs/project-memory.md)

## 框架深入学习

- [框架结构关系图](docs/framework-architecture.md)
- [全部功能模块详细说明](docs/framework-modules.md)
- [完整使用与维护手册](docs/framework-user-manual.md)
- [五阶段阶梯式学习手册](docs/framework-learning-manual.md)
- [阶段 1–7 完整原始课程记录](docs/framework-stage1-7-complete-course-record.md)
