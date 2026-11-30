# ArkTS for Sublime Text

[English](README.md) ? ????

面向 Sublime Text 4 的轻量 ArkTS / ArkUI 语言包，无需 SDK、Node.js 或其他插件。

当前版本：**0.1.2**，采用 MIT 许可证。目前尚未被 Package Control 收录，暂时使用本地安装包安装。

源码仓库：https://github.com/tinysniper/sublime-arkts

## 首版功能

- 自动识别 `.ets`（包括 `.d.ets`）。
- 关键字、类型、struct、装饰器、组件调用、字符串、模板插值、数字和注释高亮。
- 支持常见 ArkUI 嵌套与链式调用、V1/V2 装饰器。
- 沿用你的缩进偏好，支持注释快捷键、Sublime 原生括号匹配和缩进折叠。
- `Ctrl+R`（macOS：`Cmd+R`）导航到 struct、类、接口、类型别名和函数/方法声明，普通组件调用及类型引用不进入列表。
- 常见表达式位置的正则字面量高亮，支持转义、字符类和标志，不把普通除法识别为正则。
- 11 个代码片段，输入前缀后按 Tab，按 Tab 切换占位位置。

## 安装

从本项目 `dist` 取得 `ArkTS.sublime-package`，放入 Sublime 的 `Installed Packages` 文件夹。
从 GitHub 下载源码的用户需先按下方命令打包生成 `dist`，或直接按开发安装方式将源码文件夹安装为 `Packages/ArkTS`。
可通过菜单 **Preferences → Browse Packages…** 打开 `Packages`，再到其同级的 `Installed Packages`。
重开 `.ets` 文件，右下角应显示 **ArkTS**；也可手动通过 **View → Syntax → ArkTS** 选择。

开发时可将源文件夹复制为 `Packages/ArkTS`。两种安装方式二选一，避免同时保留开发目录和安装包。

如需单独设置 ArkTS，打开 **Preferences → Package Settings → ArkTS → Settings**，或在命令面板运行 **Preferences: ArkTS Settings**，然后在用户设置一侧添加自己的配置。

## 代码片段

| 前缀 | 内容 |
| --- | --- |
| `page` | @Entry 页面 |
| `component` | @Component 组件 |
| `componentv2` | @ComponentV2 组件 |
| `state` | @State 属性 |
| `local` | @Local 属性 |
| `param` | @Param 属性 |
| `builder` | @Builder 方法 |
| `foreach` | 带稳定标识生成器的 ForEach（默认字符串数组，其他类型应调整标识） |
| `column` / `row` | 布局容器 |
| `onclick` | 点击处理函数 |

片段默认不在注释和字符串中触发。V1/V2 片段需按项目 API 版本及状态管理模型选择，不能随意混用。

## 验证和打包

执行 `py -3 tools/build.py`（其他平台可用 `python3 tools/build.py`），校验 XML / JSON 和片段后生成安装包。
此步骤不代表语法引擎测试通过。

实际引擎验证：在**独立 Sublime Text 便携版**中创建 `Data/Packages/ArkTS`，复制本包的语法、配置和片段；将 `tests/engine_check.py` 复制到该便携版的 `Data/Packages/User`，然后启动便携版。测试会自动创建临时视图，检查高亮、作用域恢复、配置、注释和折叠，将结果写到 `Data/arkts-test-results.json` 并退出编辑器。`errors` 必须为空。不要将此测试脚本安装到日常使用的编辑器中。

人工验收：打开 `examples/Index.ets`，检查中文注释、组件嵌套、插值和链式调用；在花括号后按回车检查缩进；测试片段占位符及折叠展开。

2026-11-06 已在 Windows 的隔离 Sublime Text 4 build 4200 中通过 42 项实际引擎检查，记录在 `tests/last-engine-result.json`，包括声明符号导航、正则与除法区分、嵌套泛型、多行方法声明及设置分栏打开。配色由用户的 Color Scheme 决定；尚未人工确认所有主题的视觉效果，未验证 macOS/Linux。

## 当前限制

这是基于语法规则的着色，不执行类型检查。大写调用名按组件或构造调用着色，无法语义区分自定义组件和普通函数。泛型括号按运算符着色，但嵌套泛型不会干扰括号栈。正则起始位置采用保守的上下文规则，不能完全覆盖所有与除法存在歧义的位置；不解析 Unicode v 模式字符类的嵌套集合。方法符号支持常见声明，参数含对象字面量类型、无分号接口签名及匿名箭头函数不保证收录；复杂或较新 ArkTS 语法需要进一步样例验证。

本版不包含智能补全、错误诊断、格式化、编译、调试和 ArkUI 预览。

## 发布

参见[更新记录](CHANGELOG.md)、[首版计划](docs/plan.md)和 [Package Control 发布说明](docs/release.md)。
