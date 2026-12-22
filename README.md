# QQNT-LiteLoader-OneClick

给 QQNT 一键安装 [LiteLoaderQQNT](https://github.com/LiteLoaderQQNT/LiteLoaderQQNT) 的小工具：选一个 `QQ.exe`，它负责绕过完整性校验、铺好 LiteLoader、生成启动脚本，并且把两套插件目录焊到一起。

适用于 QQNT 9.9.38（`9.9.38-55173` / `-55723`），其它版本需要重新提取特征码。

## 它做了什么

1. 定位版本目录：优先读 `versions/config.json` 的 `curVersion`，否则取 build 号最大的完整目录；自动跳过"更新没下完"的空目录
2. 绕过校验：在 `QQNT.dll` 里按特征码打 23 字节补丁（`...E8 → ...B801000000`），让完整性校验函数返回 1，并把原始字节写入 `QQNT.dll.llpatch.json` 供回滚
3. 部署 LiteLoader：解压内置的 1.4.1 到 `resources/app/LiteLoaderQQNT`，顺手修掉 `store.js` 在 Node 22+ 的 `dirent.path` 崩溃
4. 改入口：`package.json` 的 `main` 指向 `loadLiteLoader.js`，原值备份到 `package.json.llbak`
5. 生成 `启动QQ-带LiteLoader.bat`（GBK 编码），内含 `set LITELOADERQQNT_PROFILE=<QQ根>\data\LiteLoader`
6. 目录联接：把 `<QQ根>\plugins` 联接（junction）到 `<QQ根>\data\LiteLoader\plugins`。这样双击 `QQ.exe` 和用 bat 启动读到的是同一份插件，不会再出现"装了插件但没效果 / 有时能用有时不能用"
7. 挡自动更新：对 `versions` 目录加 `icacls` 拒绝写入，避免热更新把补丁和 LiteLoader 冲掉

卸载时按记录逐字节还原 DLL、复原 `main`、移除联接、删除目录与 bat、解除 ACL。

## 用法

图形界面（双击 exe 或 `python QQ_LiteLoader_一键安装.py`）：

```
选择 QQ.exe → 勾选"阻止自动更新" → 安装 LiteLoader
```

命令行：

```bash
python "QQ_LiteLoader_一键安装.py" "E:\QQ\QQ.exe"                # 安装
python "QQ_LiteLoader_一键安装.py" "E:\QQ\QQ.exe" --uninstall    # 卸载还原
python "QQ_LiteLoader_一键安装.py" "E:\QQ\QQ.exe" --no-block-update
```

安装前必须完全退出 QQ（任务管理器确认没有 `QQ.exe`），否则 `QQNT.dll` 被占用会直接报错退出。

## 目录联接行为

- `<QQ根>\plugins` 不存在 → 直接 `mklink /J`
- 已存在且是真实目录 → 先把里面的插件搬进 `data\LiteLoader\plugins`，再建联接
- 遇到同名项 → 保留原处、跳过联接，日志里列出来，不覆盖你的东西
- 卸载 → 只删联接，插件本体保留

## 构建单文件 exe

```bash
pip install pyinstaller pillow
python make_icon.py
pyinstaller --onefile --windowed --icon ll_icon.ico --name "QQ_LiteLoader_OneClick" "QQ_LiteLoader_一键安装.py"
```

产物约 13 MB，不依赖 Python 环境。没有代码签名，首次运行可能触发 SmartScreen 或杀软误报。

## 验证过的场景

- QQNT 9.9.38-55173 + LiteLoader 1.4.1 实机安装，探针插件回写版本号成功
- 合成目标（伪造 `QQNT.dll`，SIG 放在指定偏移）：安装、幂等重装、卸载精确还原
- 目录联接：无 plugins 目录直接建、已有插件自动合并、同名冲突跳过
- 卸载：`main` 复原、DLL 23 字节还原、LiteLoader 目录删除、联接移除

## 已知限制

- 特征码只覆盖已验证的 9.9.38 系列；其它版本会报"特征码没命中"
- 只处理 Windows；`icacls` 挡更新需要当前用户对版本目录有权限
- 卸载不会删除 `data\LiteLoader` 下的插件与配置

## 鸣谢

- [LiteLoaderQQNT](https://github.com/LiteLoaderQQNT/LiteLoaderQQNT)
- [Mzdyl/LiteLoaderQQNT_Install](https://github.com/Mzdyl/LiteLoaderQQNT_Install)：特征码与打补丁思路来源

## License

MIT

## 相关项目

- [LiteLoaderQQNT-Anti-Recall-Fix](https://github.com/qing-lin-z/LiteLoaderQQNT-Anti-Recall-Fix)：防撤回修复版，图片会缓存到本地


## 支持的 QQ 版本

已在 **QQNT 9.9.38（9.9.38-55173）** 实机验证（列表里带「已验证」的就是这一版）。Release 页附上了对应的官方 x64 安装包，免去找版本的麻烦：

```
QQ9.9.38.55173_x64.exe
334,427,312 B
SHA256 210DA461038EED54D757084D74CC9BEE4A2F04CA4FBECAB91D332B0B3B627E45
```

原包来自腾讯官方 CDN（`qqdl.gtimg.cn`），没有改动过一个字节。55173 之后的热更新版本（如 9.9.38-55723）结构一致，装完重启若提示"版本更新中"，先截断更新再跑一次安装器即可。

