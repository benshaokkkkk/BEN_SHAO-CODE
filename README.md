# 重生之搞机之王
<img width="1280" height="800" alt="背景1" src="https://github.com/user-attachments/assets/866ad07d-1ec0-41c9-88f8-07ef45a5f28f" />



Minecraft **1.21.1** · NeoForge **21.1.268** · 以 Create **6.0.10** 为核心

## 下载安装

在 [Releases](../../releases) 页面下载 `chongsheng-gaoji-zhiwang-1.2.0-yp.mrpack`，**直接拖进 PCL2 / HMCL** 启动器窗口，按提示确认安装即可。

首次启动会自动从 Modrinth / CurseForge 下载模组（PCL2 内可切换下载源）。

## 源码

仓库主分支是整合包源码，见 [`source/`](source/)：

- `config/`、`defaultconfigs/` — 模组配置
- `kubejs/` — 脚本与资源
- `options.txt` — 游戏设置
- `mods.manifest.json` — 41 个模组的清单、校验值与下载地址
- `pack.json` — 版本、加载器、材质包清单

重新打包方法见 [`source/README.md`](source/README.md)。

## 内容

- 41 个模组：机械动力本体 6.0.10 及 13 个附属、性能优化（钠 / 实体剔除）、Iris + Complementary Reimagined r5.10 光影、地形（Tectonic / Lithostitched）、小地图、JEI、KubeJS 等
- Complementary Reimagined r5.10 光影（安装时自动下载）
- 2 个 FTB 模组（连锁破坏、FTB Library）从 CurseForge 下载

## YP（1.2.0 版本）

- 版本：`1.2.0-yp`（YP 为特色内容测试线，按规范发布为**测试版**）
- 下载：Release `v1.2.0-yp` 的 `chongsheng-gaoji-zhiwang-1.2.0-yp.mrpack`
- 41 个模组，Minecraft 1.21.1 + NeoForge 21.1.268
- 新增：机械动力：鸡蛋产线、机械动力：终极工厂、Tectonic、Lithostitched
- 移除：机械动力：筛子、机械动力：物品附加、FerriteCore、ModernFix、Lithium、ImmediatelyFast、Colorwheel、Clumps、Polymorph


## 提交与更新规范

### 分支与版本定位

| 分支 | 用途 | 发布版本类型 |
|---|---|---|
| `main` | 正式内容主线 | **正式版**（版本号无后缀，如 `v1.1.0`）|
| `by版本` | 轻量高帧测试线 | **测试版**（版本号须带 `-by` 等后缀）|
| `YP` | 特色内容测试线 | **测试版**（版本号须带 `-beta` / `-test` 等后缀）|

- **非 `main` 分支发布的版本一律视为测试版**：版本号必须带测试后缀（`-by` / `-beta` / `-alpha` / `-test` / `-rcN` / `-dev`），宣传站会自动标记为「测试版」并折叠展示。
- 正式版只能从 `main` 分支发布。

### 版本发布 Checklist

1. 更新 `source/pack.json` 的 `versionId`（与 Release tag 保持一致）
2. 同步更新 `source/mods.manifest.json`（结构 `{minecraft, neoforge, mods:[…]}`）——宣传站与 AI 助手「大鹏鸟」的实时数据源，漏更会导致网站显示 0 个模组
3. Release tag 格式：`v<versionId>[测试后缀]`
4. Release 必须附带 `.mrpack` 文件，文件名用 ASCII：`chongsheng-gaoji-zhiwang-<版本>[后缀].mrpack`
5. Release 说明（body）必须包含一行 SHA1 校验值，格式：``SHA1：`<40位十六进制>` ``（宣传站下载页与 AI 助手自动抓取展示）
6. 说明正文用 `- ` 列表逐条写更新内容（宣传站更新时间线直接渲染该列表）

### 提交规范

- 提交信息用中文，格式为「类型：描述」，类型包括：`新增` / `修复` / `调整` / `清理` / `文档` / `打包`
- 一次提交只做一件事；打包发版单独提交
- 材质包不随包分发：`pack.json` 的 resourcepacks 保持 `[]`、`options.txt` 的 resourcePacks 保持 `[""]`

### 宣传站自动同步（无需手工维护）

官网 [wecccfk.github.io](https://wecccfk.github.io) 每 30 分钟自动同步本仓库：

- Releases（版本号 / 日期 / 按发布时间排序 / 下载直链 / SHA1）→ 下载页 + 更新日志
- `pack.json` / `mods.manifest.json` → 首页徽章 + 模组图鉴 + AI 助手「大鹏鸟」
- 发布新 Release 后无需改动网站，约 30 分钟内全站自动跟进
