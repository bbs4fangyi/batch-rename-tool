# 批量文件重命名小工具（纯本地离线版）

一个纯本地运行、不联网的小工具：加前缀/后缀、查找替换、自动编号、先预览再改名、改错可撤销，自动避免重名覆盖。

本仓库由 GitHub Actions 自动在 **Windows（4核16G）/ macOS M1（3核7G）/ Linux（4核16G）** 三台云端机器上编译打包。

## 下载成品

1. 打开本仓库顶部的 **Actions** 标签。
2. 左侧选 **三平台自动构建 (Windows / macOS M1 / Linux)**。
3. 点 **Run workflow** 手动运行（或等推送自动跑），完成后在页面底部 **Artifacts** 下载：
   - `BatchRenameTool-Windows`：解压出 `BatchRenameTool.exe`，双击直接运行
   - `BatchRenameTool-macOS-M1`：解压出 `BatchRenameTool.app`，拖到「应用程序」后打开（首次打开如提示未验证开发者，右键→打开）
   - `BatchRenameTool-Linux`：解压后 `chmod +x BatchRenameTool` 运行

## 本地运行源码

```bash
python app.py
```

## 本地跑测试

```bash
python -m unittest -v test_rename_core.py
```
