# 登录与注册

[分类目录](README.md) · [接入步骤](../../../docs/组件选型.md)

沿用产品现有认证组件和自动填充语义，清除演示成功逻辑，验证错误恢复。

先加载构建目录的 index.js，host 为有尺寸的容器。挂载时自动加载表中样式。直接移植源码时先引入对应 CSS，再绑定业务行为。Lucian 试用步骤取自原始说明，Galaxy 根据标记和状态样式列出试用动作。动态生成的内容及业务回调请查看源码。

| 源码 | 挂载示例 | 样式依赖 | 标记与脚本 | 试用步骤 |
|---|---|---|---|---|
| [Sign-in card feedback](../../web/sign-in-sign-up/lucian-062-sign-in-card-feedback.html) | `DesignUI.mount(host, 'lucian-062')` | [base.css](../../web/base.css) | form、label、input、button、svg、a、script | Try any wrong password, then enter lumen2026 to see success. The eye button shows the password |
| [One-question-at-a-time sign-up](../../web/sign-in-sign-up/lucian-063-one-question-at-a-time-sign-up.html) | `DesignUI.mount(host, 'lucian-063')` | [base.css](../../web/base.css) | form、label、input、svg、button、script | Enter a name, email and password in turn and press Enter or Next. Try an invalid email too, then press a summary chip to fix it |
| [Envelope magic-link sign-in](../../web/sign-in-sign-up/lucian-064-envelope-magic-link-sign-in.html) | `DesignUI.mount(host, 'lucian-064')` | [base.css](../../web/base.css) | svg、form、label、input、button、script | Check the email and press “Email me a link”. After sending, try the locked Resend and “Use a different email” to start over |
| [Number-match device approval](../../web/sign-in-sign-up/lucian-065-number-match-device-approval.html) | `DesignUI.mount(host, 'lucian-065')` | [base.css](../../web/base.css) | svg、button、script | The other screen shows 42. Pick 42 to approve, try a different number, or deny with “It’s not me” |
| [Social sign-in buttons](../../web/sign-in-sign-up/lucian-066-social-sign-in-buttons.html) | `DesignUI.mount(host, 'lucian-066')` | [base.css](../../web/base.css) | button、svg、script | Press any provider button. When it connects, press “Use another method” to start over |
| [Lockout countdown](../../web/sign-in-sign-up/lucian-067-lockout-countdown.html) | `DesignUI.mount(host, 'lucian-067')` | [base.css](../../web/base.css) | svg、button、script | Wait 15 seconds for the lock to open. Press “Email a reset link”, or use “Sign in again” after it opens to watch from the start |
| [Read-to-agree terms](../../web/sign-in-sign-up/lucian-068-read-to-agree-terms.html) | `DesignUI.mount(host, 'lucian-068')` | [base.css](../../web/base.css) | label、input、svg、button、script | Scroll the terms box to the end, then press “Agree to all” or individual items. Required items stay locked until you have read it all |
| [Avatar crop editor](../../web/sign-in-sign-up/lucian-069-avatar-crop-editor.html) | `DesignUI.mount(host, 'lucian-069')` | [base.css](../../web/base.css) | svg、input、button、script | Drag the photo to move it and zoom with the slider or the mouse wheel. Try rotate, “Another photo” and Save. With a keyboard, move with the arrow keys and zoom with +/− |
| [Google sign-in button](../../web/sign-in-sign-up/lucian-401-google-sign-in-button.html) | `DesignUI.mount(host, 'lucian-401')` | [base.css](../../web/base.css) | button、svg、script | Press the button |
| [Social sign-in buttons](../../web/sign-in-sign-up/lucian-402-social-sign-in-buttons.html) | `DesignUI.mount(host, 'lucian-402')` | [base.css](../../web/base.css) | button、svg、script | Press any button |
| [Email sign-in form](../../web/sign-in-sign-up/lucian-403-email-sign-in-form.html) | `DesignUI.mount(host, 'lucian-403')` | [base.css](../../web/base.css) | form、input、label、button、svg、script | Try any wrong password, then sign in with lucian2026 |
| [Sign-up password](../../web/sign-in-sign-up/lucian-404-sign-up-password.html) | `DesignUI.mount(host, 'lucian-404')` | [base.css](../../web/base.css) | input、label、button、svg、script | Type a password one character at a time |
| [Password reset](../../web/sign-in-sign-up/lucian-405-password-reset.html) | `DesignUI.mount(host, 'lucian-405')` | [base.css](../../web/base.css) | form、input、label、button、svg、script | Enter an email and press Send reset link |
| [Verification code](../../web/sign-in-sign-up/lucian-406-verification-code.html) | `DesignUI.mount(host, 'lucian-406')` | [base.css](../../web/base.css) | svg、script、input | Try any wrong digits, then type or paste 482915 |
| [Passkey sign-in button](../../web/sign-in-sign-up/lucian-407-passkey-sign-in-button.html) | `DesignUI.mount(host, 'lucian-407')` | [base.css](../../web/base.css) | button、svg、script | Press Sign in with passkey |
| [Terms agreement](../../web/sign-in-sign-up/lucian-411-terms-agreement.html) | `DesignUI.mount(host, 'lucian-411')` | [base.css](../../web/base.css) | label、input、svg、button、script | Press Agree to all, then turn items off one by one |
| [PIN keypad](../../web/sign-in-sign-up/lucian-480-pin-keypad.html) | `DesignUI.mount(host, 'lucian-480')` | [base.css](../../web/base.css) | svg、button、script | Enter six digits. The demo PIN is 123456 |
