# QQNT-LiteLoader-OneClick

<p align="center">
  <b>轻量 · 简洁 · 开源 · 福瑞</b> 🐾
</p>

<p align="center">
  一个面向 Windows 的 LiteLoaderQQNT 一键安装工具
</p>

<p align="center">
  <code>Python</code> · <code>Windows</code> · <code>LiteLoaderQQNT</code>
</p>

## 📖 项目简介

QQNT-LiteLoader-OneClick 是一个面向 Windows 用户的 LiteLoaderQQNT 一键安装工具。

本项目旨在解决特定新版 QQNT 环境下，旧版 LiteLoaderQQNT 安装与运行过程中遇到的兼容性问题。

通过自动识别 QQ 安装目录、部署 LiteLoaderQQNT、处理插件目录以及备份和恢复相关配置，让安装过程更加简单。

本项目秉持「轻量 · 简洁 · 开源 · 福瑞」的理念，希望为 LiteLoaderQQNT 用户提供一个简单、易用的安装工具。

本项目是独立开发的第三方安装工具，不是 LiteLoaderQQNT 的官方版本，也不是其官方分支。

## ✨ 功能特点

| 功能 | 说明 |
| --- | --- |
| 🚀 一键安装 | 自动识别 QQ 安装目录并执行安装 |
| 🔧 兼容性处理 | 针对已验证的 QQNT 版本进行适配 |
| 📦 自动部署 | 部署 LiteLoaderQQNT 1.4.1 |
| 🔗 插件目录统一 | 使用 Junction 统一两套插件目录 |
| 💾 自动备份 | 修改前保存相关文件及配置 |
| ↩️ 卸载还原 | 根据备份记录恢复原始配置 |
| 🖥️ 图形界面 | 无需手动输入复杂命令 |
| ⚙️ 命令行支持 | 支持通过命令行执行安装和卸载 |

## 🖼️ 软件截图

<p align="center">
  <img src="docs/images/main-window.png" width="600" alt="LiteLoaderQQNT 版本面板">
</p>

<p align="center">
  <sub>安装完成后，LiteLoaderQQNT 面板显示 1.4.1 / QQNT 9.9.38-55173 / Electron 40 / Node 24.11.1 正常加载</sub>
</p>

## 📋 兼容性

| 项目 | 版本 / 状态 |
| --- | --- |
| 操作系统 | Windows |
| QQNT | 9.9.38-55173（已实机验证） |
| QQNT | 9.9.38-55723（适用范围，需进一步验证） |
| LiteLoaderQQNT | 1.4.1 |
| Python | 支持 Python 环境运行 |
| 独立 EXE | 无需单独安装 Python |

实测记录：9.9.38-55173 + LiteLoaderQQNT 1.4.1 组合已连续正常运行 5 天，期间未出现下线、安全警告或封号。

**注意：** 当前版本的兼容性处理依赖特定 QQNT 文件特征。其他 QQ 版本不保证兼容，请勿强行使用。

Release 页附带了 9.9.38-55173 的官方 x64 安装包，方便对齐版本，文件未经任何改动：

```
QQ9.9.38.55173_x64.exe   334,427,312 B
SHA256 210DA461038EED54D757084D74CC9BEE4A2F04CA4FBECAB91D332B0B3B627E45
```

## 🚀 使用方法

### 方式一：使用图形界面

1. 从 Releases 获取本项目的安装器。
2. 确保 QQ 已完全退出。
3. 启动安装器。
4. 选择本机已经安装的 QQ.exe。
5. 根据提示选择安装选项。
6. 等待安装完成。

### 方式二：使用 Python

安装依赖：

```bash
pip install -r requirements.txt
```

执行安装：

```bash
python QQ_LiteLoader_一键安装.py "E:\QQ\QQ.exe"
```

卸载并恢复：

```bash
python QQ_LiteLoader_一键安装.py "E:\QQ\QQ.exe" --uninstall
```

不阻止自动更新：

```bash
python QQ_LiteLoader_一键安装.py "E:\QQ\QQ.exe" --no-block-update
```

## 🔄 安装与卸载

安装器会在修改相关文件前保存备份信息。卸载时，根据记录执行对应的恢复操作，包括：

- 恢复 `QQNT.dll` 原始字节。
- 恢复 `package.json` 原始入口。
- 移除创建的目录联接。
- 删除安装器创建的启动脚本。
- 清除安装器设置的目录权限限制。

用户原有的插件和配置会尽可能保留。

建议在安装或卸载前备份 QQ 目录及重要插件配置。

## ⚠️ 风险与免责声明

本项目属于第三方 QQNT 修改工具，不隶属于腾讯，也未获得腾讯官方背书。

使用本项目可能产生以下风险：

- 修改 QQ 客户端文件可能触发客户端安全机制。
- 第三方加载器可能导致 QQ 异常、崩溃或账号受到安全限制。
- QQ 更新可能导致兼容性失效。
- 阻止自动更新可能使客户端无法及时获得安全更新。
- 第三方插件可能带来额外的隐私和安全风险。

本项目不承诺能够规避腾讯的所有检测，也不保证账号不会受到限制。

请用户自行评估风险，并确保使用符合相关软件协议和适用法律。

建议优先使用 QQ 官方渠道获取和更新 QQ 客户端。本项目不对 QQ 客户端做任何再分发，Release 中附带的安装包为腾讯官方 CDN 原文件，校验值见兼容性一节。

## 📦 第三方组件与鸣谢

本项目使用了 LiteLoaderQQNT 相关组件。感谢原项目及相关开发者的工作：

- https://github.com/LiteLoaderQQNT/LiteLoaderQQNT
- https://github.com/Mzdyl/LiteLoaderQQNT_Install

本项目与上述项目相互独立。第三方组件的版权及许可证应以各自项目的实际许可文件为准。

## 🛠️ 开发与构建

本项目主要使用 Python 开发。

构建独立 EXE：

```bash
pip install pyinstaller pillow
python make_icon.py
pyinstaller --onefile --windowed --icon ll_icon.ico --name "QQ_LiteLoader_OneClick" "QQ_LiteLoader_一键安装.py"
```

## 🐛 问题反馈

如果你在使用过程中遇到问题，欢迎提交 GitHub Issue。

提交问题时建议附上：

- QQNT 版本号
- Windows 版本
- 安装器版本
- 错误提示或日志
- 问题出现的操作步骤

请勿上传 QQ 账号、密码、聊天记录或其他隐私信息。

## 📄 License

本项目采用 MIT License。

请注意，第三方组件不一定采用相同许可证，使用及再分发时应遵循各自的授权条件。

## 相关项目

- [LiteLoaderQQNT-Anti-Recall-Fix](https://github.com/qing-lin-z/LiteLoaderQQNT-Anti-Recall-Fix)：防撤回修复版，图片会缓存到本地

<p align="center">
  <b>QQNT-LiteLoader-OneClick</b>
</p>

<p align="center">
  轻量 · 简洁 · 开源 · 福瑞 🐾
</p>
