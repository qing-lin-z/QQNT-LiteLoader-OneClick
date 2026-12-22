# v1.1.0

单文件 exe，13.0 MB，无需 Python 环境，双击即可给指定 QQNT 安装 LiteLoaderQQNT。

## 本版改动

- 新增插件目录联接：`<QQ根>\plugins` 联接到 `<QQ根>\data\LiteLoader\plugins`，双击 QQ.exe 与 bat 启动读到同一套插件
- 根目录已有 plugins 时先合并再联接，同名项保留原处并跳过
- 卸载只移除联接，插件本体不动
- 内置 LiteLoaderQQNT 1.4.1，附带 Node 22+ 的 `store.js` 兼容修复

## 使用

```
完全退出 QQ → 运行 exe → 选择 QQ.exe → 安装 LiteLoader
```

命令行：`QQ_LiteLoader_OneClick.exe "E:\QQ\QQ.exe"`，卸载加 `--uninstall`。

## 校验

- 合成目标实测：补丁命中、main 改写、LiteLoader 部署、联接建立、幂等重装、卸载逐字节还原
- 实机 9.9.38-55173 安装成功，LiteLoader 面板正常显示版本

exe 未做代码签名，首次运行可能触发 SmartScreen 或杀软误报。
## 资产

- `QQ_LiteLoader_OneClick.exe` 13,069,301 B —— 安装器本体
- `QQ9.9.38.55173_x64.exe` 334,427,312 B —— 已验证可用的 QQNT 官方安装包，SHA256 `210DA461038EED54D757084D74CC9BEE4A2F04CA4FBECAB91D332B0B3B627E45`，未做任何改动，来源腾讯官方 CDN