# 工作流程与来源

| 环节 | 技能或资料 | 使用方法 |
| --- | --- | --- |
| 视觉方向 | [canvas-design](../../canvas-design/SKILL.md) | 用剪影、留白和材质区分奖项。展页先看造型，再看文字。 |
| 六视图 | [FreeCAD TechDraw 正投影文档](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/TechDraw_ProjectionGroup.md) | 让六个相机视角指向同一个模型，分开提供斜视及局部。 |
| 组件建模 | [Blender glTF 2.0 手册](https://docs.blender.org/manual/en/latest/addons/import_export/scene_gltf2.html) | 统一尺寸和导出方向，检查法线、文字转网格和模型材质。 |
| 印刷稿 | [pdf](../../pdf/SKILL.md) | 合并逐页输出，用 pdfinfo 检查页面大小和页数，用 pdftotext 核对文字，用 pdftoppm 审视版面。 |
| 页面排版 | [frontend-design](../../frontend-design/SKILL.md) | 把模型放在页面中心，保持名次和视角操作容易找到。 |
| 交互 | [threejs-interaction](../../threejs-interaction/SKILL.md) | OrbitControls 支持鼠标和触控，保留键盘与固定视角。 |
| 模型加载 | [threejs-loaders](../../threejs-loaders/SKILL.md) | 内嵌模型时使用 GLTFLoader.parseAsync；按世界边界框居中和定出合适的镜头距离。 |
| 流程验证 | [playwright](../../playwright/SKILL.md) | 验证切换后确实显示对应场景。对比转动、缩放前后的画面，检查小屏布局和外部请求。 |
| 发现新技能 | [find-skills](../../find-skills/SKILL.md) | 查证上游、固定版本并保留许可证与必要资源。 |

可复用的表现方法是从同一组组件生成 GLB 和分面图。PDF 展示页可用渲染图，六视图用矢量投影。模型没有现成审批或制造条件时，交接描述保留需要确认的项和示意尺寸。
