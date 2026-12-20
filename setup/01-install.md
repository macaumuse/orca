# 01　检测并安装

## 先查现状

在新建的可信目录中运行。脚本仅需 Python 3.9+ 标准库，Windows 可用 `py -3`，macOS / Linux 用 `python3` 替换下文的 `python`。没有 Python 可直接按下表安装。

```sh
python orca_setup.py
python orca_setup.py --plan
```

第一条只显示操作系统、架构、命令是否在 PATH 中及候选包名。第二条联网读取 [GitHub 稳定版](https://github.com/stablyai/orca/releases/latest)地址及摘要。Windows 在宿主机运行，WSL 内不要安装桌面版。核对系统“关于”中的原生架构，尤其是模拟运行的终端。macOS 可查“关于本机”，Linux 用 `uname -m`。架构不明就停止。

| 桌面系统 | x64 / Intel | ARM64 / Apple 芯片 |
| --- | --- | --- |
| Windows | orca-windows-setup.exe | orca-windows-setup-arm64.exe |
| macOS | orca-macos-x64.dmg | orca-macos-arm64.dmg |
| Linux | orca-linux.AppImage | orca-linux-arm64.AppImage |

在系统应用列表、应用程序文件夹或启动器核对现有 Orca IDE。已有安装先打开检查版本。Linux 的 `orca` 可能是读屏器，全文 Orca 命令在 Linux 均改用 `orca-ide`。命令缺失时检查 Settings → General → Orca CLI，注册后重开终端。仅对已确认来源的命令运行 `orca --version`、`git --version`。需要 Git 仓库功能且 Git 缺失时按 [Git 官网](https://git-scm.com/downloads)补装。

## 安装缺失的桌面版

从[官方安装页](https://orca.dev/docs/install)核对平台和文件名。勿下载 runtime、server、源码或预发布包。选择其一。

- `python orca_setup.py --download` 下载到当前目录中新建的独立子目录，仅校验。若先前做过 plan，核对版本与摘要未变。Windows 可用 `Get-AuthenticodeSignature` 复查签名状态为 Valid。
- 授权安装且已核对平台时可直接用 `python orca_setup.py --open`，会重新下载、校验并启动安装器、打开磁盘映像或运行 AppImage。只在需要时执行一次。SHA-256 来自同一官方发布记录，可发现传输损坏，不能替代系统签名检查。
- 手动下载也应对照官方发布页资产摘要，用 PowerShell 的 `Get-FileHash`、macOS 的 `shasum -a 256` 或 Linux 的 `sha256sum` 校验。摘要缺失、不符、证书或系统警告异常时停止，向 IT 核实。

Windows 按安装向导完成。macOS 将 Orca 拖入 Applications 再启动。Linux 请先在长期保留的独立目录中下载 AppImage，手动安装时给该文件添加用户执行权限再运行。不要删除使用中的 AppImage。系统限制 AppImage 时可请 IT 按官方文档选同架构 deb 或 rpm。

首次打开确认能进入主界面，再[配置 Agent](02-agents.md)。
