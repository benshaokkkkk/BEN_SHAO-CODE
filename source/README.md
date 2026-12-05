# 整合包源码

这是「重生之搞机之王」的可编辑源文件，成品 `.mrpack` 在仓库的 **Releases** 页面下载。

## 目录

```
config/              模组配置（运行时生成，可改）
defaultconfigs/      新世界默认配置
kubejs/              KubeJS 脚本与资源
  client_scripts/    客户端脚本
  server_scripts/    服务端脚本
  startup_scripts/   启动脚本
options.txt          游戏内设置
mods.manifest.json   模组清单（46 个，含 SHA1 / 下载地址）
pack.json            整合包元数据（版本、加载器、材质包清单）
```

## mods.manifest.json

| 字段 | 说明 |
|---|---|
| `name` | 模组中文名 |
| `file` | 安装后路径，如 `mods/xxx.jar` |
| `originalName` | 实例里带中文前缀的原始文件名 |
| `sha1` / `size` | 文件校验值 |
| `source` | `modrinth`（安装时自动下载）或 `bundled`（打进 overrides） |
| `project` / `version` / `url` | Modrinth 项目 ID、版本号、直链 |

## 重新打包成 mrpack

1. 按 `mods.manifest.json` 生成 `modrinth.index.json`：
   - `files` 收录 `source = modrinth` 的条目（`path`、`hashes.sha1/sha512`、`downloads`、`fileSize`）
   - `dependencies` 填 `pack.json` 里的 `minecraft` / `neoforge`
2. `overrides/` 放入：`config/`、`defaultconfigs/`、`kubejs/`、`options.txt`、`shaderpacks/`、`pack.png`（包图标，复制仓库根目录的 `logo-icon-512.png` 并重命名，`modrinth.index.json` 的 `icon` 字段填 `pack.png`），以及 `source = bundled` 的模组 jar（放到 `overrides/mods/`）
3. 把 `modrinth.index.json` 和 `overrides/` 一起 zip 成 `.mrpack` 即可

## 未包含

- 存档、日志、崩溃报告
- 材质包（清单见 `pack.json` 的 `resourcepacks`，体积约 110 MB，需自行放入 `resourcepacks/`）
- 原版客户端 jar（启动器自动下载）
