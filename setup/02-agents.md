# 02　配置服务商、账号和模型

先选同事已有使用权限的服务。服务商决定使用哪套工具，账号决定身份和额度，模型决定本次会话用哪个模型。Orca Relay 登录与模型账号分别授权。

1. 用 `orca agent installed` 在本机确认识别结果，只报告所需工具是否可用。先复用现有安装。缺失且有授权时，按 [Codex 官方说明](https://github.com/openai/codex)在已有 npm 的环境运行 `npm install -g @openai/codex`，或在已有 Homebrew 的 Mac 运行 `brew install --cask codex`。[Claude Code 官方安装](https://code.claude.com/docs/en/setup)在 Windows 可用 `winget install Anthropic.ClaudeCode`，其他系统按官方页选择对应方式。核实包源，避免重复安装。重启终端并重新检测。
2. 新装可在 Settings → General → Updates 选择 Check，保留稳定版。保持默认权限提示。打开专用空文件夹作为测试项目，避免把业务资料发给模型。
3. 已有工具登录可选 System default。需要第二个账号时，本人在 Settings → AI Provider Accounts 选择正确电脑及 Codex 或 Claude Code，点 Add Account，在浏览器核对身份并授权。第二次可用隐私窗口避免复用旧登录。逐个添加，仅限获准的账号。
4. 本人点底部状态栏对应账号标记，选择目标账号，核对选中状态。也可在设置中选回 System default。切换前先等任务结束。按[官方账号说明](https://orca.dev/docs/agents/codex-hot-swap)，已开的 Codex Chat 可能在下一条消息使用新账号，运行中的终端需重启才能切换。不同组织之间请开独立空会话，避免旧上下文跨账号发送。
5. 在测试项目中新建 Agent 会话，选择 Codex 或 Claude Code。用 `orca agent models --agent codex` 查看当前候选，Claude 换成 `claude`。在启动选项或支持的 Chat 模型菜单选一个可用模型。再新建会话选另一模型，核对显示。列表随版本、工作区和权限变化，只有一个模型时保留默认并注明。获得用量许可后，可在已确认的测试工作区运行 `orca agent launch --agent codex --model <模型ID> --prompt "不要调用工具，只回复 OK"`，先将整个占位符替换为实际 ID。

**本人可选的终端方式**（勿把输出贴入聊天）。在目标电脑上执行 `orca account add --agent codex`，按提示登录。用 `orca account list --agent codex` 自行查看 ID，执行 `orca account select --agent codex --account <账号ID>`。将占位符替换为 ID，选回工具原登录时填 `system`。Claude 将 codex 换为 claude。首次使用前核对本机对应的 `--help`。

下一步是[手机配对](03-mobile.md)。
