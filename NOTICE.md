# 署名与授权

© 2026 Smutek0814。项目原创规范、示例、素材和配套脚本按 [CC BY-NC 4.0](LICENSE) 授权。第三方资料、商标、产品界面和依赖保留各自权利与许可。

可以非商业使用、复制和改编。分享原版或改版时，应保留作者署名、来源和许可链接。发布改版时还应说明修改内容。商业使用需要另行取得权利人授权。

## 署名示例

> 基于 Smutek0814 的 [UI Design Specification](https://github.com/Smutek0814/UI-Design-Specification)，按 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) 使用。修改内容包括重新组织移动端导航规则和替换示例配色。

署名可放在 README、作品说明或合理可见的位置。署名不得暗示原作者认可改版。

本说明便于查阅。许可条款见 [LICENSE](LICENSE)。

## 组件库与依赖

组件实现、示例与样式分别遵守原始许可。对应提交在 [来源记录](components/sources.json) 中。集成修改包括目录重排、移除应用工程、Gradle 组合构建、设计变量映射、代码索引和组件样式隔离。保留源码头部和模块内的附加声明。

- [Mochi Compose](components/licenses/mochi.txt) · [第三方说明](components/compose/mochi/THIRD_PARTY_NOTICES.md)
- [Miuix](components/licenses/miuix.txt)
- [Lucian](components/licenses/lucian.txt)
- [Galaxy](components/licenses/galaxy.txt)
- [Tailwind CSS](components/licenses/tailwindcss.txt)

## 内置上游源码

components/upstream 下 13 个源码目录分别保留各自授权、版权声明和包内许可。仓库与提交见 manifest.json，逐文件摘要见同名 .sha256。仅排除 Motion 的 Yarn 依赖缓存。axe-core 的两段测试视频保留原画面，音轨换为 Radix 的 440 Hz 测试音，详见 manifest.json 的 modified 字段，长路径图像映射见 renamed。字体文件适用各字体随附条款。项目原创许可只适用于原创部分。


## After Hours 的素材与集成

展厅使用 Unsplash 街头实拍。照片地址、许可、字体、图标及直接编译的第三方源码声明在 demos/web/public/CREDITS.txt 和同目录文本文件中。原片按 CSS 布局进行取景和亮度调整。Web 端使用 Vite 别名解析本地 shadcn/ui 的 cn 帮助函数，Sonner 直接读取 src，Embla 采用运行时入口，Lucide 从 SVG 原文件按需打包。第三方内容按原许可使用。
