# 外部设计案例

## 在宽窗里找到组件

[Fluent 布局](https://fluent2.microsoft.design/layout)提供桌面空间组织参考。展厅的场景导航与组件导航分别控制画面和页面位置。用户把焦点移到下一场时，选中样式仍指向当前场景。用 Tab、Enter、Shift+Tab 验证位置，连切三次后只保留最后一组内容。

## 在手机上记一笔支出

参照 [Material 文本框](https://m3.material.io/components/text-fields/overview) 让输入与错误靠在一起。试输 12.345，金额仍可编辑，提示精确到分。改为 12.34 保存，月支出只增加 12.34。放大文字后确认分类可换行，底部动作可滚动到达。

## 同一份账在两种系统中显示

参考 [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/) 的平台交互。iOS 用系统展示与关闭动作，Android 支持系统返回。核对同一条账的金额、分类和取消结果。滑动关闭和返回键各做一次，重新打开应看到原始已存数据。

## 图表怎样接受核对

参考 [Carbon 图表](https://carbondesignsystem.com/data-visualization/overview/) 的数据表达。两类支出同额时维持稳定次序。把值和类别写在图形旁，长标签换行。只有收入时说明当月暂无支出。按类别合计等于支出总额，显示比例只在最后一步取整。

## 把案例转成评审问题

[第一份清单](https://x.com/double_burger_2/status/2127367679514394754)可以用来查原型、浮层和键盘交互；[第二份清单](https://x.com/lwssfxhj/status/2135463881267110356)补足本地字体、触摸轮播和自动检查。面对边缘弹层，先验证定位、焦点和关闭，再添加入场过渡。面对多场景展示，先检查手指拖动与按钮是否到达相同结果，再尝试滚动编排。用[资源与验收](资源与验收.md)记录证据和待确认项。
