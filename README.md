# 批量文件重命名小工具（纯本地离线版）

一个纯本地运行、不联网的小工具：加前缀/后缀、查找替换、自动编号、先预览再改名、改错可撤销，自动避免重名覆盖。

本仓库由 GitHub Actions 自动在 **Windows（4核16G）/ macOS M1（3核7G）/ Linux（4核16G）** 三台云端机器上编译打包。

## 发布正式版（永久固定下载链接，推荐）

1. 打开仓库顶部的 **Actions** 标签。
2. 左侧选 **三平台自动构建与发布 (Windows / macOS M1 / Linux)**。
3. 点右侧 **Run workflow**，在弹出的输入框里填版本号，例如 `v1.0.0`（每次发新版换个新号，如 `v1.0.1`），再点绿色 **Run workflow**。
4. 等三平台编译全部完成后，会自动发布到仓库右侧的 **Releases** 页面：
   `https://github.com/bbs4fangyi/batch-rename-tool/releases`
5. 打开 Release 页面，直接把对应系统的安装包链接发给别人下载即可，**永久有效**。

## 临时试运行（不发布正式版）

Run workflow 时**版本号留空**，只会生成临时 Artifacts（默认保留 7 天）。

## 各平台安装包说明

| 平台 | Release 中的文件名 | 使用方法 |
|---|---|---|
| Windows 10/11 | `BatchRenameTool-vX-Windows.exe` | 双击直接运行 |
| macOS（M1 芯片） | `BatchRenameTool-vX-macOS-M1.zip` | 解压后右键 → 打开（首次），或拖到「应用程序」 |
| Linux（x86_64） | `BatchRenameTool-vX-Linux.tar.gz` | 解压后 `chmod +x BatchRenameTool` 运行 |

## 本地运行源码

```bash
python app.py
```

## 本地跑测试

```bash
python -m unittest -v test_rename_core.py
```
