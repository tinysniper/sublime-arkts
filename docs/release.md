# Package Control 发布准备

[English](release.en.md) · 简体中文

包名：`ArkTS`。首个版本：`0.1.0`，准备收录版本：`0.1.1`。目标版本：Sublime Text 4 build 4107 及以上，实际验证版本见测试结果。

本包运行时仅包含语法和配置资源，不运行 Python/Node.js，不连接网络，不要求安装 DevEco Studio。

## 公开前必须确定

- 已选择 MIT 许可证，版权署名为 `ArkTS contributors`；公开前可按作者意愿调整署名。
- 用户已创建公开仓库 `https://github.com/tinysniper/sublime-arkts`，2026-11-06 已通过 GitHub API 确认可访问。
- README 中的截图：使用真实 Sublime Text 截图，展示示例代码、符号导航和主题名称。

## 发布验证

1. 运行 `py -3 tools/build.py`，检查生成的 `dist/ArkTS.sublime-package`。
2. 按 README 在隔离便携版中运行实际引擎检查，确认结果的 `errors` 为空。
3. 用生成的安装包进行人工检查，确认高亮、Ctrl+R、片段、缩进、注释及折叠。确认常用主题下可读。
4. 完成 README、CHANGELOG、LICENSE，确保版本号与 Git 标签一致。
5. 将源文件上传到选定公开仓库，创建与 VERSION 一致的标签。不要把自动退出编辑器的测试脚本放到运行时包顶层。

## 提交收录

以 Package Control 当时的官方文档和收录仓库说明为准：

- https://packagecontrol.io/docs/submitting_a_package
- https://github.com/wbond/package_control_channel

通常在收录仓库的 `repository/a.json` 中按名称排序添加包记录，并提交 PR。包记录包含 `name`、公开仓库 `details`，以及 `releases` 中的 Sublime 版本约束（`>=4107`）和 Git 标签发现设置（`tags: true`）。本地打包脚本已排除测试脚本；Package Control 从 Git 标签安装的内容也应核对，保持测试脚本位于 `tests/`。

已按实际仓库地址准备 `docs/package-control-entry.json`，这是收录条目的草稿，不是已收录记录。源码和 `0.1.0` 标签已公开；收录准备版本 `0.1.1` 补充 Git archive 排除规则、设置菜单和命令面板入口。上线前应通过收录仓库的校验流程检查实际 JSON 条目，并检查包名是否有冲突。

2026-11-06 已通过 GitHub Contents API 检查收录仓库 `repository/a.json`：未发现名称含 ArkTS 的条目，当前记录结构采用 `schema_version: 3.0.0`，并使用上述 `details` / `releases` / `tags` 字段。官方提交说明网页本次访问超时，公开提交前仍需复核最新收录要求；包名状态也应届时重查。

后续更新：修改 `VERSION` 与 `CHANGELOG.md`、运行验证、推送新的语义化版本标签，按 Package Control 的抓取机制分发。
