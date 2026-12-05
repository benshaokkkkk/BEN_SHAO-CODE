<div align="center">
  <img src="logo.png" width="240" alt="重生之搞机之王 Logo"/>
</div>

# 重生之搞机之王

<div align="center">

![重生之搞机之王](banner.png)

**Minecraft 1.21.1 · NeoForge 21.1.268 · 以 Create 6.0.10 为核心**

**46 个模组 · 机械动力及 15 个附属 · 轻量高帧版**

</div>

## 下载安装

在 [Releases](../../releases) 页面下载正式版 `chongsheng-gaoji-zhiwang-1.1.0.mrpack`（或尝鲜版 `…-1.1.0-by.mrpack`），**直接拖进 PCL2 / HMCL** 启动器窗口，按提示确认安装即可。

首次启动会自动从 Modrinth 下载模组（PCL2 内可切换下载源）。两个 FTB 模组（FTB Library、FTB Ultimine 连锁破坏）来自 CurseForge，已内置在包内，无需联网下载。

## 源码

仓库主分支是整合包源码，见 [`source/`](source/)：

- `config/`、`defaultconfigs/` — 模组配置
- `kubejs/` — 脚本与资源
- `options.txt` — 游戏设置
- `mods.manifest.json` — 46 个模组的清单、校验值与下载地址
- `pack.json` — 版本、加载器、包图标

重新打包方法见 [`source/README.md`](source/README.md)。

## 内容

- 46 个模组：机械动力本体及 15 个附属、性能优化（钠 / 铱 / 实体剔除 / FerriteCore / ModernFix / Lithium / ImmediatelyFast / Clumps）、Colorwheel（光影 + 机械动力渲染兼容）、Polymorph（配方冲突修复）、小地图、JEI、KubeJS 等
- Complementary Reimagined r5.10 光影
- 2 个 FTB 模组（连锁破坏、FTB Library）Modrinth 无源，已内置在 overrides

## by版本（1.1.0-by · 轻量高帧版）

本分支在 1.0.0 基础上做性能和清理，**不改变玩法**：

- **新增 7 个模组**（均为 NeoForge 1.21.1 正式版，SHA1 已校验）：
  FerriteCore、ModernFix、Lithium、ImmediatelyFast、Clumps、Colorwheel、Polymorph
- Colorwheel 让 Iris 光影能和 Create 的 Flywheel 渲染共存，官方支持 Complementary Reimagined r5.7 及以上，无需额外补丁
- 清理已卸载模组遗留的配置：Cold Sweat、Thirst Was Taken、Create: Enchantment Industry、Create: Diesel Generators、Create: Factory Logistics
- KubeJS 网页服务已关闭，并清空了泄露的 auth 密钥
- 新增 `.gitignore`

> **1.1.0-by 的 `.mrpack` 已发布**：在 [Releases](../../releases) 页面下载正式版 `chongsheng-gaoji-zhiwang-1.1.0.mrpack`（或尝鲜版 `…-1.1.0-by.mrpack`），拖进 PCL2 / HMCL 安装即可。
