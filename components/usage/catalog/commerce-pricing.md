# 价格比较

[分类目录](README.md) · [接入步骤](../../../docs/组件选型.md)

统一币种、周期与精度，展示完整条件。切换方案时复核总额和当前项。

先加载构建目录的 index.js，host 为有尺寸的容器。挂载时自动加载表中样式。直接移植源码时先引入对应 CSS，再绑定业务行为。Lucian 试用步骤取自原始说明，Galaxy 根据标记和状态样式列出试用动作。动态生成的内容及业务回调请查看源码。

| 源码 | 挂载示例 | 样式依赖 | 标记与脚本 | 试用步骤 |
|---|---|---|---|---|
| [Leader-lined product hotspots](../../web/commerce-pricing/lucian-203-leader-lined-product-hotspots.html) | `DesignUI.mount(host, 'lucian-203')` | [base.css](../../web/base.css) | svg、script | Hover the pins on the headphones, then try the color dots below |
| [Plan comparison with differences only](../../web/commerce-pricing/lucian-217-plan-comparison-with-differences-only.html) | `DesignUI.mount(host, 'lucian-217')` | [base.css](../../web/base.css) | button、script、svg | Rest the pointer on a table cell, then turn on Differences only |
| [Sticky buy bar with option sheet](../../web/commerce-pricing/lucian-221-sticky-buy-bar-with-option-sheet.html) | `DesignUI.mount(host, 'lucian-221')` | [base.css](../../web/base.css) | svg、button、script | Scroll down until the sticky bar appears, press Buy and pick a size |
| [Order summary that recalculates with a promo code](../../web/commerce-pricing/lucian-230-order-summary-that-recalculates-with-a-promo-c.html) | `DesignUI.mount(host, 'lucian-230')` | [base.css](../../web/base.css) | button、svg、input、script | Press Have a promo code? and enter WELCOME10 |
| [Cart drawer with free-shipping bar](../../web/commerce-pricing/lucian-240-cart-drawer-with-free-shipping-bar.html) | `DesignUI.mount(host, 'lucian-240')` | [base.css](../../web/base.css) | button、svg、script | Press Add to cart, then raise a quantity or remove an item |
| [Mid-article membership paywall](../../web/commerce-pricing/lucian-259-mid-article-membership-paywall.html) | `DesignUI.mount(host, 'lucian-259')` | [base.css](../../web/base.css) | button、script | Scroll down and press Start free on the membership card |
| [Delivery promise with order cutoff](../../web/commerce-pricing/lucian-265-delivery-promise-with-order-cutoff.html) | `DesignUI.mount(host, 'lucian-265')` | [base.css](../../web/base.css) | button、svg、script | Press the address button and switch regions |
| [Seat-based price calculator](../../web/commerce-pricing/lucian-278-seat-based-price-calculator.html) | `DesignUI.mount(host, 'lucian-278')` | [base.css](../../web/base.css) | button、script | Drag the team size bar left and right, and try yearly billing too |
| [Save offer before canceling](../../web/commerce-pricing/lucian-283-save-offer-before-canceling.html) | `DesignUI.mount(host, 'lucian-283')` | [base.css](../../web/base.css) | button、svg、script | Press Cancel subscription, choose a reason, then accept the offer |
| [Expandable product details](../../web/commerce-pricing/lucian-288-expandable-product-details.html) | `DesignUI.mount(host, 'lucian-288')` | [base.css](../../web/base.css) | svg、button、script | Scroll down and press Show more, then collapse it again at the end |
| [Product compare tray](../../web/commerce-pricing/lucian-293-product-compare-tray.html) | `DesignUI.mount(host, 'lucian-293')` | [base.css](../../web/base.css) | button、svg、script | Check compare on two or three products, then press Compare |
| [Tear-off discount coupon](../../web/commerce-pricing/lucian-298-tear-off-discount-coupon.html) | `DesignUI.mount(host, 'lucian-298')` | [base.css](../../web/base.css) | button、svg、script | Press Get on the right side of the coupon, then copy the code |
| [Filter drawer with live result count](../../web/commerce-pricing/lucian-305-filter-drawer-with-live-result-count.html) | `DesignUI.mount(host, 'lucian-305')` | [base.css](../../web/base.css) | button、svg、script | Open Filter, pick a color and size, drag the price bar, then press Show |
| [Coffee cup that fits its size](../../web/commerce-pricing/lucian-313-coffee-cup-that-fits-its-size.html) | `DesignUI.mount(host, 'lucian-313')` | [base.css](../../web/base.css) | svg、button、script | Pick a size below, then change the shots and milk |
| [Rolling trending searches](../../web/commerce-pricing/lucian-322-rolling-trending-searches.html) | `DesignUI.mount(host, 'lucian-322')` | [base.css](../../web/base.css) | label、svg、input、button、script | Press the trending line to open the list, then pick a term |
| [Laptop that wakes when opened](../../web/commerce-pricing/lucian-334-laptop-that-wakes-when-opened.html) | `DesignUI.mount(host, 'lucian-334')` | [base.css](../../web/base.css) | svg、button、script | Drag the lid up and down, or press to open and close it |
| [Spin-and-open soda can](../../web/commerce-pricing/lucian-345-spin-and-open-soda-can.html) | `DesignUI.mount(host, 'lucian-345')` | [base.css](../../web/base.css) | canvas、button、script | Drag the can sideways to spin it, then change the flavor or open it |
| [Watch under the loupe](../../web/commerce-pricing/lucian-356-watch-under-the-loupe.html) | `DesignUI.mount(host, 'lucian-356')` | [base.css](../../web/base.css) | svg、script | Move the cursor over the watch, and press to change the magnification |
| [Plan switch](../../web/commerce-pricing/lucian-423-plan-switch.html) | `DesignUI.mount(host, 'lucian-423')` | [base.css](../../web/base.css) | button、svg、script | Switch between monthly and yearly |
| [Product card](../../web/commerce-pricing/lucian-441-product-card.html) | `DesignUI.mount(host, 'lucian-441')` | [base.css](../../web/base.css) | button、svg、script | Try the color chips, the heart and Add |
| [Add to cart](../../web/commerce-pricing/lucian-442-add-to-cart.html) | `DesignUI.mount(host, 'lucian-442')` | [base.css](../../web/base.css) | button、svg、script | Press Add a few times |
| [Payment method](../../web/commerce-pricing/lucian-443-payment-method.html) | `DesignUI.mount(host, 'lucian-443')` | [base.css](../../web/base.css) | label、input、svg、script | Tap a payment method. Arrow keys move it too |
| [Checkout steps](../../web/commerce-pricing/lucian-444-checkout-steps.html) | `DesignUI.mount(host, 'lucian-444')` | [base.css](../../web/base.css) | script、svg、button | Tap the steps to move back and forth. Arrow keys work too |
| [Apply a coupon](../../web/commerce-pricing/lucian-445-apply-a-coupon.html) | `DesignUI.mount(host, 'lucian-445')` | [base.css](../../web/base.css) | input、button、script | Enter WELCOME10 and press Apply. Other codes show an error |
