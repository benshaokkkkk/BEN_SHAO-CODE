# 整合包源码

这是「重生之搞机之王」的可编辑源文件，成品 `.mrpack` 在仓库的 **Releases** 页面下载。

## 目录

```
config/              模组配置（运行时生成，可改）
kubejs/              KubeJS 脚本与资源
  client_scripts/    客户端脚本
  server_scripts/    服务端脚本
  startup_scripts/   启动脚本
options.txt          游戏内设置
mods.manifest.json   模组清单（41 个，含 SHA1 / 下载地址）
pack.json            整合包元数据（版本、加载器、材质包清单）
```

## mods.manifest.json

| 字段 | 说明 |
|---|---|
| `name` | 文件名（含中文前缀） |
| `file` | 安装后路径，如 `mods/xxx.jar` |
| `originalName` | 实例里带中文前缀的原始文件名 |
| `sha1` / `size` | 文件校验值 |
| `source` | `modrinth` / `curseforge`（安装时自动下载）或 `bundled`（打进 overrides） |
| `project` / `version` / `url` | Modrinth 项目 ID、版本号、直链（CurseForge 条目 `project` / `version` 留空） |

## 重新打包成 mrpack

1. 按 `mods.manifest.json` 生成 `modrinth.index.json`：
   - `files` 收录模组条目，以及需要安装时自动下载的文件（如光影 `shaderpacks/*.zip`）
2. `overrides/` 放入：`config/`、`kubejs/`、`options.txt`，以及 `source = bundled` 的模组 jar（放到 `overrides/mods/`，本版无）
3. 把 `modrinth.index.json` 和 `overrides/` 一起 zip 成 `.mrpack`（zip 内路径用 `/`，`modrinth.index.json` 必须在根目录）

## 未包含

- 存档、日志、崩溃报告
- 材质包（清单见 `pack.json` 的 `resourcepacks`，体积约 110 MB，需自行放入 `resourcepacks/`）
- 原版客户端 jar（启动器自动下载）

## 本版说明（1.2.0-yp）

- 41 个模组全部走下载源（39 个 Modrinth + 2 个 CurseForge 的 FTB 模组），`bundledMods` 为 0
- Complementary Reimagined r5.10 光影随包自动下载
- 模组变动：新增「机械动力：鸡蛋产线」「机械动力：终极工厂」「Tectonic」「Lithostitched」；移除「机械动力：筛子」「机械动力：物品附加」「FerriteCore」「ModernFix」「Lithium」「ImmediatelyFast」「Colorwheel」「Clumps」「Polymorph」
