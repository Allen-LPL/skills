---
name: e2e-automation
description: >-
  Default workflow for Web automation and Electron.js desktop client E2E testing.
  Routes standard web tasks to jev-ego (ego lite), complex web edge cases to ego-browser,
  and Electron.js / native desktop interactions to cua-driver. The model plans tasks
  and acceptance criteria first, reuses logged-in profiles, and pauses for user verification
  on CAPTCHA or human-verification gates.
---

# 通用自动化与端到端测试工具规范

## 1. 先规划，再执行（由模型自主整理任务与验收）

收到用户的自然语言目标后，先输出简短的**执行计划**，再开始操作：
- **任务拆解**：将目标拆为按顺序可执行的步骤，并标注每步使用的工具。
- **验收标准（Pass 条件）**：自行定义可观测、可验证的客观标准（如目标 URL、页面关键文本、DOM/表单状态、Electron 窗口元素或接口结果），不得仅凭“操作已点击”或 `DONE` 判定通过。

## 2. 工具路由优先级

1. **常规 Web 操作 → 首选 `jev-ego`（默认浏览器：ego lite）**
   - 适用：打开网页、搜索、表单填写、点击、下拉选择、多步跳转与状态读取。
   - 规范：
     - 用 `jev-ego serve --url <URL> --goal '<目标>'` 启动单个 TaskSpace 并全程复用。
     - 用 `jev-ego observe` + `jev-ego act <OP> <INDEX> [TEXT]`（或 `suggest`/`step`）操作；只使用索引表中出现的编号，不编造选择器，不依赖截图循环。
     - 被遮挡时先 `observe` 处理遮挡层；任务完成或阻塞时必须执行 `jev-ego stop` 清理守护进程。

2. **Web 边界场景 → 回退 `ego-browser`**
   - 适用：文件上传、新开弹窗/多标签页、JS 原生弹窗、Canvas、Shadow DOM、iframe，以及 `jev-ego` 索引表未覆盖的控件。
   - 尽量复用当前 `spaceId`，完成后切回主流程。

3. **Electron.js 客户端与桌面原生交互 → 使用 `cua-driver`**
   - 适用：Electron.js 桌面应用自动化测试、原生菜单栏、系统文件选择框、剪贴板/快捷键、托盘/多窗口切换，以及 **Electron ↔ 浏览器跨应用联动**（如 OAuth 登录回跳）。
   - 规范：
     - 先用 `list_apps` / `list_windows` 定位目标应用，用 `get_accessibility_tree` / `get_window_state` 获取结构化元素，优先使用 snapshot 绑定的元素 token、`invoke_menu` 和 `hotkey`；仅在自定义 Canvas 或未暴露 AX 节点时回退坐标点击。
     - 每次关键操作后通过 `verify_state` 或重新抓取快照确认状态收敛，避免盲目固定 sleep。

## 3. 登录、鉴权与人机校验处理

- **登录态复用**：优先检查并复用 `ego-browser` 中已登录的对应 Profile（涉及个人账号前先确认 Profile 规则），避免重复登录。
- **需要登录时**：若用户提供了测试账号/授权凭据，按正常登录流程完成输入与提交，并在登录后校验登录态生效（如头像、用户名、跳转后的目标页）。
- **碰到验证码 / 人机校验（CAPTCHA、滑块、短信/二次验证等）**：
  - 严禁尝试自动破解、绕过或无限重试验证码。
  - 立即暂停当前步骤，保持可见浏览器/客户端窗口处于当前验证页面，明确告知用户“已到达登录/验证码环节，请在窗口中完成验证后回复继续”。
  - 待用户完成验证后，重新 `observe` / 抓取窗口状态确认已通过，再继续后续步骤。

## 4. 验证、留证与汇报格式

- **独立断言**：所有验收标准必须通过最新一次快照、页面文本或窗口状态独立验证。
- **失败留证**：若任一步失败或阻塞，附上当前 `jev-ego observe` 表格或 `cua-driver` 窗口摘要/截图，写明预期与实际差异。
- **最终汇报**：
  1. **结论**：PASS / FAIL / BLOCKED
  2. **任务与验收清单**：逐条列出模型整理的验收项及实测结果
  3. **执行路径**：关键步骤与所选工具（`jev-ego` / `ego-browser` / `cua-driver`）
  4. **阻塞或异常说明**（如有）
