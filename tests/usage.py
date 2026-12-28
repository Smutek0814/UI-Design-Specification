"""按现有索引生成可在仓库内阅读的接入清单。"""
from collections import defaultdict
import re


WEB = {
    "buttons": ("按钮", "绑定一次点击或提交，显式设置 type。等待时阻止重复提交，失败后恢复焦点。"),
    "cards": ("卡片", "绑定对象 ID、标题和目的地。主链接与收藏按钮分开，避免嵌套交互。"),
    "loaders": ("加载", "由请求状态决定显示与结束。为所属区域设置忙碌状态，减少动效时改用文字。"),
    "selection": ("选择", "使用受控值与变更回调。核对键盘切换、关联标签、禁用和失败回滚。"),
    "inputs": ("输入", "提供名称、初值、约束和错误关联。保留输入法组合与粘贴行为。"),
    "forms": ("表单", "用表单统一提交，校验失败定位首个错误，保留其余输入。"),
    "patterns": ("纹理", "用作局部装饰背景，禁止拦截输入。强制颜色下移除，复测前景。"),
    "tooltips": ("工具提示", "关联触发器，焦点和悬停均可查看，Esc 关闭，触屏提供解释入口。"),
    "notifications": ("通知", "按事件 ID 合并重复通知，区分紧急程度，持久化必要的恢复操作。"),
    "charts": ("图表", "绑定数据、单位和范围。标出缺测，提供键盘查询和表格替代。"),
    "navigation": ("导航", "绑定真实路由和当前位置。复验深链、返回、键盘与滚动恢复。"),
    "layout-schedule-design": ("日程布局", "给事件绑定稳定 ID、时区和起止时间，检查重叠、跨日与键盘改期。"),
    "document-data-editing": ("文档与编辑", "由宿主持有版本、选区和撤销记录。取消编辑后还原原值。"),
    "workflow-systems": ("工作流", "每一步映射到真实业务状态。验证中断恢复、重复操作与过期响应。"),
    "sections": ("内容分区", "传入标题层级、内容与真实去向，检查空集合和窄窗阅读顺序。"),
    "commerce-pricing": ("价格比较", "统一币种、周期与精度，展示完整条件。切换方案时复核总额和当前项。"),
    "hero-backgrounds": ("主视觉", "按容器裁切，保证前景文字可读，加载失败回退实底。"),
    "app-screens": ("整页界面", "拆分路由、数据与操作，替换样本数据，分别复验加载、错误和返回。"),
    "text-motion": ("文字动效", "保留完整可读文本，动效副本对读屏隐藏，减弱动态时直接显示终态。"),
    "sign-in-sign-up": ("登录与注册", "沿用产品现有认证组件和自动填充语义，清除演示成功逻辑，验证错误恢复。"),
    "scroll-motion": ("滚动动效", "保留自然滚动与锚点，离屏停止更新，减少动效时所有内容仍可见。"),
    "site-builder-tools": ("页面工具", "绑定文档、选区与命令，拖动有键盘替代，取消后恢复布局。"),
    "social-proof": ("评价展示", "使用获准展示的真实内容，说明来源，支持暂停轮播和完整阅读。"),
    "promos-rewards": ("活动反馈", "由实际规则决定可用性、结果与截止时间，移除演示倒计时和虚构记录。"),
    "cursor-hover": ("指针反馈", "仅在支持悬停时启用，保留原点击区与键盘焦点，触控可直接操作。"),
    "feedback": ("结果反馈", "区分首次为空、筛选为空和失败，按实际情况提供创建、清除或重试。"),
}


def interaction(code):
    hint = re.search(r"How to use it: (.+)", code)
    if hint:
        return hint.group(1).strip().replace("|", "｜").replace("<", "&lt;")
    cues = []
    for pattern, action in (
        (r":checked|<input[^>]+(?:checkbox|radio)", "切换选项"),
        (r"<(?:input|textarea)\b", "聚焦输入"),
        (r":hover|hover:", "指针悬停"),
        (r":active|active:", "按下并释放"),
        (r"<button\b", "点击按钮"),
        (r"animation(?:-name)?\s*:|animate-", "观察动画"),
    ):
        if re.search(pattern, code, re.I):
            cues.append(action)
    return "、".join(cues) or "核对静态布局与内容"


def build_usage(src, rows, write):
    folder = src / "usage" / "catalog"
    groups = defaultdict(list)
    for row in rows:
        key = row["group"] if row["platform"] == "web" else row["source"]
        groups[key].append(row)
    contents = ["# 组件接入清单", "",
                "按 ID 搜索对应分类，点击名称查看源码或 Kotlin 用法。每次构建从组件索引重新生成。",
                "", "[接入步骤与公共 API](../../../docs/组件选型.md) · [外部库源码与验收](../../../docs/资源与验收.md)", "",
                "| 分类 | 条目 | 用途与复验 |", "|---|---:|---|"]
    guides = dict(WEB)
    guides["mochi"] = ("Mochi", "先核对源码所在模块与目标平台，再用产品状态驱动控件。")
    guides["miuix"] = ("Miuix", "按基础、偏好与材质选模块，核对浮层宿主和实色回退。")
    for key, items in sorted(groups.items()):
        title, rule = guides[key]
        contents.append(f"| [{title}]({key}.md) | {len(items)} | {rule} |")
        lines = [f"# {title}", "", "[分类目录](README.md) · [接入步骤](../../../docs/组件选型.md)", "", rule, ""]
        web = key in WEB
        if web:
            lines.extend(["先加载构建目录的 index.js，host 为有尺寸的容器。挂载时自动加载表中样式。直接移植源码时先引入对应 CSS，再绑定业务行为。Lucian 试用步骤取自原始说明，Galaxy 根据标记和状态样式列出试用动作。动态生成的内容及业务回调请查看源码。", "",
                          "| 源码 | 挂载示例 | 样式依赖 | 标记与脚本 | 试用步骤 |", "|---|---|---|---|---|"])
        else:
            lines.extend(["点击名称查看参数与示例。按 ID 调用 DesignUI.read 可提取参考文件，实际编译请引用完整模块。", "",
                          "| 用法 | ID | 分类 | 适用场景 |", "|---|---|---|---|"])
        for row in items:
            name = row["title"].replace("|", "｜")
            link = f"[{name}](../../{row['path']})"
            ident = row["id"]
            if web:
                code = (src / row["path"]).read_text(encoding="utf-8-sig")
                tags = re.findall(r"<(button|input|select|textarea|form|a|label|canvas|svg|script)\b", code, re.I)
                summary = "、".join(dict.fromkeys(tags)) or "查看结构"
                base = {"ux": "base", "utilities": "utilities", "": ""}[row["base"]]
                css = f"[{base}.css](../../web/{base}.css)" if base else "片段自带"
                lines.append(f"| {link} | `DesignUI.mount(host, '{ident}')` | {css} | {summary} | {interaction(code)} |")
            else:
                summary = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", row["description"])
                description = summary.replace("|", "｜").replace("\n", " ")
                lines.append(f"| {link} | `{ident}` | {row['group']} | {description or name} |")
        write(folder / f"{key}.md", "\n".join(lines) + "\n")
    write(folder / "README.md", "\n".join(contents) + "\n")
