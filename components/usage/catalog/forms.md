# 表单

[分类目录](README.md) · [接入步骤](../../../docs/组件选型.md)

用表单统一提交，校验失败定位首个错误，保留其余输入。

先加载构建目录的 index.js，host 为有尺寸的容器。挂载时自动加载表中样式。直接移植源码时先引入对应 CSS，再绑定业务行为。Lucian 试用步骤取自原始说明，Galaxy 根据标记和状态样式列出试用动作。动态生成的内容及业务回调请查看源码。

| 源码 | 挂载示例 | 样式依赖 | 标记与脚本 | 试用步骤 |
|---|---|---|---|---|
| [Country-aware phone number input](../../web/forms/lucian-209-country-aware-phone-number-input.html) | `DesignUI.mount(host, 'lucian-209')` | [base.css](../../web/base.css) | label、button、svg、input、script | Type a number, then switch the country to see the format change |
| [Cookie consent with a bite](../../web/forms/lucian-225-cookie-consent-with-a-bite.html) | `DesignUI.mount(host, 'lucian-225')` | [base.css](../../web/base.css) | button、script、svg | Open Settings, flip a switch and save, then reopen with the leftover cookie button |
| [One-touch passkey sign-in](../../web/forms/lucian-232-one-touch-passkey-sign-in.html) | `DesignUI.mount(host, 'lucian-232')` | [base.css](../../web/base.css) | button、svg、script | Press Sign in with a passkey and watch the fingerprint check finish |
| [Form validation that takes you to errors](../../web/forms/lucian-244-form-validation-that-takes-you-to-errors.html) | `DesignUI.mount(host, 'lucian-244')` | [base.css](../../web/base.css) | form、button、script、label、input | Press Sign up at the bottom, then fix the wrong fields one by one |
| [Email input that catches typos](../../web/forms/lucian-264-email-input-that-catches-typos.html) | `DesignUI.mount(host, 'lucian-264')` | [base.css](../../web/base.css) | label、input、svg、button、script | Misspell the email as gmial.com, then press the suggestion below |
| [Button that morphs into a form](../../web/forms/lucian-274-button-that-morphs-into-a-form.html) | `DesignUI.mount(host, 'lucian-274')` | [base.css](../../web/base.css) | button、svg、input、script | Press the button, enter an email and send it. Esc closes it |
| [Booking slot that splits to confirm](../../web/forms/lucian-279-booking-slot-that-splits-to-confirm.html) | `DesignUI.mount(host, 'lucian-279')` | [base.css](../../web/base.css) | svg、script、button | Pick a date, press a time, then press Confirm |
| [Contact form that adapts to the request](../../web/forms/lucian-295-contact-form-that-adapts-to-the-request.html) | `DesignUI.mount(host, 'lucian-295')` | [base.css](../../web/base.css) | label、input、button、svg、textarea、script | Switch the request type, write a message and send it |
| [Search-to-fill shipping address](../../web/forms/lucian-304-search-to-fill-shipping-address.html) | `DesignUI.mount(host, 'lucian-304')` | [base.css](../../web/base.css) | svg、input、label、button、script | Type a street name into the address field and pick a result |
| [Slide-to-cancel voice recorder](../../web/forms/lucian-333-slide-to-cancel-voice-recorder.html) | `DesignUI.mount(host, 'lucian-333')` | [base.css](../../web/base.css) | svg、button、script | Hold the mic button and let go to send, or slide left while holding to cancel |
| [Bouncing map pin drop](../../web/forms/lucian-344-bouncing-map-pin-drop.html) | `DesignUI.mount(host, 'lucian-344')` | [base.css](../../web/base.css) | button、svg、script | Tap anywhere on the map to drop a pin, then tap the pin to remove it |
| [Padlock toggle with lifting shackle](../../web/forms/lucian-350-padlock-toggle-with-lifting-shackle.html) | `DesignUI.mount(host, 'lucian-350')` | [base.css](../../web/base.css) | button、svg、script | Press the padlock to share the document or lock it again |
| [Cloud autosave indicator](../../web/forms/lucian-355-cloud-autosave-indicator.html) | `DesignUI.mount(host, 'lucian-355')` | [base.css](../../web/base.css) | input、svg、textarea、button、script | Type in the body, and toggle offline with the switch below |
| [Waitlist position that moves up with referrals](../../web/forms/lucian-365-waitlist-position-that-moves-up-with-referrals.html) | `DesignUI.mount(host, 'lucian-365')` | [base.css](../../web/base.css) | svg、input、button、script | Enter an email and join, then invite friends to move up |
| [Face-changing satisfaction slider](../../web/forms/lucian-380-face-changing-satisfaction-slider.html) | `DesignUI.mount(host, 'lucian-380')` | [base.css](../../web/base.css) | svg、input、button、script | Slide the control below left and right, then press ‘Send’ |
| [Cookie banner](../../web/forms/lucian-409-cookie-banner.html) | `DesignUI.mount(host, 'lucian-409')` | [base.css](../../web/base.css) | button、script、svg | Press Allow, then Essential only |
| [Cookie preferences](../../web/forms/lucian-410-cookie-preferences.html) | `DesignUI.mount(host, 'lucian-410')` | [base.css](../../web/base.css) | svg、label、input、button、script | Flip the switches and watch the cookie’s chocolate chips |
| [Newsletter subscribe](../../web/forms/lucian-427-newsletter-subscribe.html) | `DesignUI.mount(host, 'lucian-427')` | [base.css](../../web/base.css) | form、label、input、button、svg、script | Enter an email and press Subscribe. Press the check to start over |
| [Contact form](../../web/forms/lucian-428-contact-form.html) | `DesignUI.mount(host, 'lucian-428')` | [base.css](../../web/base.css) | form、label、input、textarea、button、svg、script | Fill in the fields and press Send. Sending with empty fields makes them shake |
| [Input states](../../web/forms/lucian-434-input-states.html) | `DesignUI.mount(host, 'lucian-434')` | [base.css](../../web/base.css) | label、input、svg、script | Type part of an email and pause, then finish it |
| [Character limit](../../web/forms/lucian-467-character-limit.html) | `DesignUI.mount(host, 'lucian-467')` | [base.css](../../web/base.css) | label、textarea、svg、button、script | Type past the 40-character limit |
| [Signature pad](../../web/forms/lucian-468-signature-pad.html) | `DesignUI.mount(host, 'lucian-468')` | [base.css](../../web/base.css) | svg、canvas、button、script | Sign the pad, then press Done |
| [Invite people](../../web/forms/lucian-473-invite-people.html) | `DesignUI.mount(host, 'lucian-473')` | [base.css](../../web/base.css) | input、svg、select、button、script | Type an email, press Enter, then press Send invites |
| [Helpless wasp 32](../../web/forms/galaxy-2129-3bdel3ziz-t-helpless-wasp-32.html) | `DesignUI.mount(host, 'galaxy-2129')` | 片段自带 | form、label、input | 聚焦输入、指针悬停、按下并释放 |
| [Shy gecko 42](../../web/forms/galaxy-2130-admin12121-shy-gecko-42.html) | `DesignUI.mount(host, 'galaxy-2130')` | 片段自带 | button、svg、label、input、textarea | 聚焦输入、指针悬停、点击按钮 |
| [Stale snail 53](../../web/forms/galaxy-2131-amit-dasit-stale-snail-53.html) | `DesignUI.mount(host, 'galaxy-2131')` | 片段自带 | input、form、button、label | 切换选项、聚焦输入、指针悬停、点击按钮 |
| [Massive wombat 91](../../web/forms/galaxy-2132-ameth1208-massive-wombat-91.html) | `DesignUI.mount(host, 'galaxy-2132')` | [utilities.css](../../web/utilities.css) | label、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Cowardly cougar 44](../../web/forms/galaxy-2133-anthonypreite-cowardly-cougar-44.html) | `DesignUI.mount(host, 'galaxy-2133')` | 片段自带 | form、input、button、a | 聚焦输入、指针悬停、点击按钮 |
| [Purple zebra 43](../../web/forms/galaxy-2134-cksunandh-purple-zebra-43.html) | `DesignUI.mount(host, 'galaxy-2134')` | 片段自带 | input、label | 聚焦输入、指针悬停 |
| [Fuzzy lionfish 82](../../web/forms/galaxy-2135-clawhack1-fuzzy-lionfish-82.html) | `DesignUI.mount(host, 'galaxy-2135')` | 片段自带 | form、label、input、textarea、button | 聚焦输入、指针悬停、点击按钮 |
| [Rare husky 48](../../web/forms/galaxy-2136-cybercom682-rare-husky-48.html) | `DesignUI.mount(host, 'galaxy-2136')` | [utilities.css](../../web/utilities.css) | form、label、input、button、a | 聚焦输入、指针悬停、点击按钮 |
| [Short panther 37](../../web/forms/galaxy-2137-d3oxy-short-panther-37.html) | `DesignUI.mount(host, 'galaxy-2137')` | 片段自带 | form、button、svg、input | 聚焦输入、指针悬停、点击按钮 |
| [Empty skunk 88](../../web/forms/galaxy-2138-davidtm96-empty-skunk-88.html) | `DesignUI.mount(host, 'galaxy-2138')` | 片段自带 | form、input、textarea、button | 聚焦输入、指针悬停、点击按钮 |
| [Bitter goose 93](../../web/forms/galaxy-2139-fahadarnob52539-bitter-goose-93.html) | `DesignUI.mount(host, 'galaxy-2139')` | 片段自带 | form、input、a | 聚焦输入 |
| [Proud fox 45](../../web/forms/galaxy-2140-galahhad-proud-fox-45.html) | `DesignUI.mount(host, 'galaxy-2140')` | 片段自带 | form、input、button、a、svg | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Unlucky rat 64](../../web/forms/galaxy-2141-galahhad-unlucky-rat-64.html) | `DesignUI.mount(host, 'galaxy-2141')` | 片段自带 | form、label、input、button、svg | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Dangerous mouse 44](../../web/forms/galaxy-2142-harsha2lucky-dangerous-mouse-44.html) | `DesignUI.mount(host, 'galaxy-2142')` | 片段自带 | form、input、svg、label、a、button | 聚焦输入、指针悬停、点击按钮 |
| [Selfish newt 61](../../web/forms/galaxy-2143-hoseinparvaresh-selfish-newt-61.html) | `DesignUI.mount(host, 'galaxy-2143')` | 片段自带 | form、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Purple stingray 37](../../web/forms/galaxy-2144-itskrish01-purple-stingray-37.html) | `DesignUI.mount(host, 'galaxy-2144')` | [utilities.css](../../web/utilities.css) | input、label、svg、button | 切换选项、聚焦输入、指针悬停、点击按钮 |
| [Chatty ladybug 95](../../web/forms/galaxy-2145-javierrocadev-chatty-ladybug-95.html) | `DesignUI.mount(host, 'galaxy-2145')` | [utilities.css](../../web/utilities.css) | form、label、input、a、button | 聚焦输入、指针悬停、点击按钮 |
| [Fresh moth 39](../../web/forms/galaxy-2146-javierrocadev-fresh-moth-39.html) | `DesignUI.mount(host, 'galaxy-2146')` | [utilities.css](../../web/utilities.css) | a、svg、form、label、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Quick horse 31](../../web/forms/galaxy-2147-javierrocadev-quick-horse-31.html) | `DesignUI.mount(host, 'galaxy-2147')` | [utilities.css](../../web/utilities.css) | form、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Shy elephant 25](../../web/forms/galaxy-2148-javierrocadev-shy-elephant-25.html) | `DesignUI.mount(host, 'galaxy-2148')` | [utilities.css](../../web/utilities.css) | form、label、input、textarea、button | 聚焦输入、指针悬停、点击按钮 |
| [Shy jellyfish 2](../../web/forms/galaxy-2149-jerome-w-90-shy-jellyfish-2.html) | `DesignUI.mount(host, 'galaxy-2149')` | 片段自带 | svg、button | 指针悬停、点击按钮 |
| [Afraid frog 82](../../web/forms/galaxy-2150-jkhuger-afraid-frog-82.html) | `DesignUI.mount(host, 'galaxy-2150')` | 片段自带 | a、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Sharp panda 27](../../web/forms/galaxy-2151-jkhuger-sharp-panda-27.html) | `DesignUI.mount(host, 'galaxy-2151')` | 片段自带 | a、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Curly seahorse 18](../../web/forms/galaxy-2152-john-cfo-curly-seahorse-18.html) | `DesignUI.mount(host, 'galaxy-2152')` | 片段自带 | form、input、a | 聚焦输入、指针悬停 |
| [Spicy horse 10](../../web/forms/galaxy-2153-john-cfo-spicy-horse-10.html) | `DesignUI.mount(host, 'galaxy-2153')` | 片段自带 | form、input、button、a | 聚焦输入、指针悬停、点击按钮、观察动画 |
| [Bad cheetah 74](../../web/forms/galaxy-2154-johnnycsilva-bad-cheetah-74.html) | `DesignUI.mount(host, 'galaxy-2154')` | 片段自带 | form、label、svg、input、button | 切换选项、聚焦输入、指针悬停、点击按钮 |
| [Honest lionfish 67](../../web/forms/galaxy-2155-khelvers-honest-lionfish-67.html) | `DesignUI.mount(host, 'galaxy-2155')` | 片段自带 | form、input、button、svg | 聚焦输入、指针悬停、点击按钮、观察动画 |
| [Hot panther 2](../../web/forms/galaxy-2156-khelvers-hot-panther-2.html) | `DesignUI.mount(host, 'galaxy-2156')` | 片段自带 | input、button | 聚焦输入、指针悬停、点击按钮 |
| [Spicy impala 38](../../web/forms/galaxy-2157-khelvers-spicy-impala-38.html) | `DesignUI.mount(host, 'galaxy-2157')` | 片段自带 | form、input、button | 聚焦输入、指针悬停、点击按钮、观察动画 |
| [Lazy chicken 4](../../web/forms/galaxy-2158-leryley-lazy-chicken-4.html) | `DesignUI.mount(host, 'galaxy-2158')` | [utilities.css](../../web/utilities.css) | form、input、a、button | 切换选项、聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Orange cobra 86](../../web/forms/galaxy-2159-logariusiv-orange-cobra-86.html) | `DesignUI.mount(host, 'galaxy-2159')` | 片段自带 | form、label、input、button | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Perfect husky 48](../../web/forms/galaxy-2160-manish-tamang-perfect-husky-48.html) | `DesignUI.mount(host, 'galaxy-2160')` | [utilities.css](../../web/utilities.css) | a、label、input、button、svg | 聚焦输入、指针悬停、点击按钮 |
| [Pink duck 8](../../web/forms/galaxy-2161-mikeandrewdesigner-pink-duck-8.html) | `DesignUI.mount(host, 'galaxy-2161')` | 片段自带 | input | 聚焦输入、指针悬停、观察动画 |
| [Fat kangaroo 51](../../web/forms/galaxy-2162-mr-roy-alt-fat-kangaroo-51.html) | `DesignUI.mount(host, 'galaxy-2162')` | 片段自带 | form、input、label、button | 切换选项、聚焦输入、指针悬停、点击按钮 |
| [Selfish pug 28](../../web/forms/galaxy-2163-phelix652-selfish-pug-28.html) | `DesignUI.mount(host, 'galaxy-2163')` | 片段自带 | form、svg、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Rare dragon 75](../../web/forms/galaxy-2164-piyush831-rare-dragon-75.html) | `DesignUI.mount(host, 'galaxy-2164')` | 片段自带 | form、label、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Bitter pig 24](../../web/forms/galaxy-2165-praashoo7-bitter-pig-24.html) | `DesignUI.mount(host, 'galaxy-2165')` | 片段自带 | form、input、button | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Brave moose 56](../../web/forms/galaxy-2166-praashoo7-brave-moose-56.html) | `DesignUI.mount(host, 'galaxy-2166')` | 片段自带 | form、svg、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Short horse 99](../../web/forms/galaxy-2167-praashoo7-short-horse-99.html) | `DesignUI.mount(host, 'galaxy-2167')` | 片段自带 | form、input、button | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Slippery treefrog 69](../../web/forms/galaxy-2168-praashoo7-slippery-treefrog-69.html) | `DesignUI.mount(host, 'galaxy-2168')` | 片段自带 | form、svg、input、button | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Good dodo 80](../../web/forms/galaxy-2169-priyanshugupta28-good-dodo-80.html) | `DesignUI.mount(host, 'galaxy-2169')` | 片段自带 | form、label、input | 聚焦输入、指针悬停 |
| [Fat husky 58](../../web/forms/galaxy-2170-rashadghzi-fat-husky-58.html) | `DesignUI.mount(host, 'galaxy-2170')` | [utilities.css](../../web/utilities.css) | form、label、input、textarea、button、svg | 聚焦输入、指针悬停、点击按钮 |
| [Wise crab 44](../../web/forms/galaxy-2171-rashadghzi-wise-crab-44.html) | `DesignUI.mount(host, 'galaxy-2171')` | [utilities.css](../../web/utilities.css) | form、button、svg、input | 聚焦输入、指针悬停、点击按钮 |
| [Pretty snake 70](../../web/forms/galaxy-2172-selfmadesystem-pretty-snake-70.html) | `DesignUI.mount(host, 'galaxy-2172')` | 片段自带 | input、label、form、button、a、svg | 切换选项、聚焦输入、点击按钮、观察动画 |
| [Sour fireant 94](../../web/forms/galaxy-2173-shamaun-nabi-sour-fireant-94.html) | `DesignUI.mount(host, 'galaxy-2173')` | [utilities.css](../../web/utilities.css) | form、label、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Stupid elephant 53](../../web/forms/galaxy-2174-shamaun-nabi-stupid-elephant-53.html) | `DesignUI.mount(host, 'galaxy-2174')` | [utilities.css](../../web/utilities.css) | form、label、input、a、button、svg | 聚焦输入、指针悬停、点击按钮 |
| [Gentle goat 33](../../web/forms/galaxy-2175-shoh2008-gentle-goat-33.html) | `DesignUI.mount(host, 'galaxy-2175')` | 片段自带 | input、label、button | 聚焦输入、按下并释放、点击按钮 |
| [Stale wasp 53](../../web/forms/galaxy-2176-shoh2008-stale-wasp-53.html) | `DesignUI.mount(host, 'galaxy-2176')` | 片段自带 | form、input、button | 聚焦输入、点击按钮 |
| [Black cheetah 92](../../web/forms/galaxy-2177-smit-prajapati-black-cheetah-92.html) | `DesignUI.mount(host, 'galaxy-2177')` | 片段自带 | input、textarea | 聚焦输入、指针悬停 |
| [Swift liger 76](../../web/forms/galaxy-2178-smit-prajapati-swift-liger-76.html) | `DesignUI.mount(host, 'galaxy-2178')` | 片段自带 | form、input、a、button、svg | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Curly jellyfish 22](../../web/forms/galaxy-2179-smookydev-curly-jellyfish-22.html) | `DesignUI.mount(host, 'galaxy-2179')` | [utilities.css](../../web/utilities.css) | form、label、input、button | 切换选项、聚焦输入、指针悬停、点击按钮 |
| [Witty treefrog 29](../../web/forms/galaxy-2180-smookydev-witty-treefrog-29.html) | `DesignUI.mount(host, 'galaxy-2180')` | [utilities.css](../../web/utilities.css) | svg、input、a、button | 聚焦输入、指针悬停、点击按钮 |
| [Selfish dragon 64](../../web/forms/galaxy-2181-spacious74-selfish-dragon-64.html) | `DesignUI.mount(host, 'galaxy-2181')` | 片段自带 | form、input、label、button | 聚焦输入、按下并释放、点击按钮 |
| [Neat fly 82](../../web/forms/galaxy-2182-steeveeg-neat-fly-82.html) | `DesignUI.mount(host, 'galaxy-2182')` | 片段自带 | form、input、button、a、svg | 聚焦输入、指针悬停、点击按钮 |
| [Ancient cobra 42](../../web/forms/galaxy-2183-stefanr1901-ancient-cobra-42.html) | `DesignUI.mount(host, 'galaxy-2183')` | 片段自带 | form、label、input、textarea、button | 聚焦输入、指针悬停、点击按钮 |
| [Brave dog 61](../../web/forms/galaxy-2184-syedshahzaib7-brave-dog-61.html) | `DesignUI.mount(host, 'galaxy-2184')` | 片段自带 | form、input、label、a、button | 切换选项、聚焦输入、指针悬停、点击按钮 |
| [Strange deer 62](../../web/forms/galaxy-2185-tasneemhatem97-strange-deer-62.html) | `DesignUI.mount(host, 'galaxy-2185')` | 片段自带 | form、input、button、a | 聚焦输入、指针悬停、点击按钮 |
| [Splendid catfish 27](../../web/forms/galaxy-2186-vitorbaraodias-splendid-catfish-27.html) | `DesignUI.mount(host, 'galaxy-2186')` | 片段自带 | form、input、label、a、button | 聚焦输入、指针悬停、点击按钮 |
| [Dangerous puma 90](../../web/forms/galaxy-2187-yaya12085-dangerous-puma-90.html) | `DesignUI.mount(host, 'galaxy-2187')` | [utilities.css](../../web/utilities.css) | form、label、input、a、button | 聚焦输入、点击按钮 |
| [Foolish dog 36](../../web/forms/galaxy-2188-yaya12085-foolish-dog-36.html) | `DesignUI.mount(host, 'galaxy-2188')` | 片段自带 | form、label、input | 聚焦输入、指针悬停 |
| [Foolish husky 65](../../web/forms/galaxy-2189-yaya12085-foolish-husky-65.html) | `DesignUI.mount(host, 'galaxy-2189')` | 片段自带 | form、input、label、a | 切换选项、聚焦输入、指针悬停 |
| [Friendly emu 87](../../web/forms/galaxy-2190-yaya12085-friendly-emu-87.html) | `DesignUI.mount(host, 'galaxy-2190')` | 片段自带 | form、input、label、textarea、button | 聚焦输入、指针悬停、点击按钮 |
| [Horrible grasshopper 43](../../web/forms/galaxy-2191-yaya12085-horrible-grasshopper-43.html) | `DesignUI.mount(host, 'galaxy-2191')` | 片段自带 | form、label、input、button | 聚焦输入、点击按钮 |
| [Kind deer 40](../../web/forms/galaxy-2192-yaya12085-kind-deer-40.html) | `DesignUI.mount(host, 'galaxy-2192')` | 片段自带 | form、input、button | 聚焦输入、点击按钮 |
| [Massive warthog 99](../../web/forms/galaxy-2193-yaya12085-massive-warthog-99.html) | `DesignUI.mount(host, 'galaxy-2193')` | [utilities.css](../../web/utilities.css) | input、label、button | 切换选项、聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Nasty wolverine 41](../../web/forms/galaxy-2194-yaya12085-nasty-wolverine-41.html) | `DesignUI.mount(host, 'galaxy-2194')` | 片段自带 | form、label、input | 聚焦输入、指针悬停 |
| [Ordinary octopus 24](../../web/forms/galaxy-2195-yaya12085-ordinary-octopus-24.html) | `DesignUI.mount(host, 'galaxy-2195')` | [utilities.css](../../web/utilities.css) | input、label、button | 切换选项、聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Polite goose 24](../../web/forms/galaxy-2196-yaya12085-polite-goose-24.html) | `DesignUI.mount(host, 'galaxy-2196')` | [utilities.css](../../web/utilities.css) | form、label、input、a、button | 切换选项、聚焦输入、指针悬停、点击按钮 |
| [Selfish impala 100](../../web/forms/galaxy-2197-yaya12085-selfish-impala-100.html) | `DesignUI.mount(host, 'galaxy-2197')` | 片段自带 | form、input、label、button、a | 切换选项、聚焦输入、点击按钮 |
| [Short panda 24](../../web/forms/galaxy-2198-yaya12085-short-panda-24.html) | `DesignUI.mount(host, 'galaxy-2198')` | 片段自带 | form、label、input、a、button、svg | 聚焦输入、指针悬停、点击按钮 |
| [Short turtle 53](../../web/forms/galaxy-2199-yaya12085-short-turtle-53.html) | `DesignUI.mount(host, 'galaxy-2199')` | 片段自带 | form、label、input、button、a | 聚焦输入、指针悬停、点击按钮、观察动画 |
| [Smart seahorse 4](../../web/forms/galaxy-2200-yaya12085-smart-seahorse-4.html) | `DesignUI.mount(host, 'galaxy-2200')` | 片段自带 | form、input、a | 聚焦输入、指针悬停 |
| [Spicy panther 48](../../web/forms/galaxy-2201-yaya12085-spicy-panther-48.html) | `DesignUI.mount(host, 'galaxy-2201')` | 片段自带 | form、input、button | 聚焦输入、点击按钮 |
| [Stupid starfish 12](../../web/forms/galaxy-2202-yaya12085-stupid-starfish-12.html) | `DesignUI.mount(host, 'galaxy-2202')` | 片段自带 | form、input、svg、button、a | 聚焦输入、点击按钮 |
| [Tender moose 95](../../web/forms/galaxy-2203-yaya12085-tender-moose-95.html) | `DesignUI.mount(host, 'galaxy-2203')` | 片段自带 | label、svg、input | 聚焦输入 |
| [Weak dodo 82](../../web/forms/galaxy-2204-yaya12085-weak-dodo-82.html) | `DesignUI.mount(host, 'galaxy-2204')` | 片段自带 | form、input、textarea、button | 聚焦输入、点击按钮 |
| [White treefrog 57](../../web/forms/galaxy-2205-yaya12085-white-treefrog-57.html) | `DesignUI.mount(host, 'galaxy-2205')` | 片段自带 | form、input、label、svg、a、button | 聚焦输入、点击按钮 |
| [Yellow goat 62](../../web/forms/galaxy-2206-yaya12085-yellow-goat-62.html) | `DesignUI.mount(host, 'galaxy-2206')` | 片段自带 | svg、label、input | 聚焦输入 |
| [Tall bear 23](../../web/forms/galaxy-2207-aadium-tall-bear-23.html) | `DesignUI.mount(host, 'galaxy-2207')` | 片段自带 | form、input、textarea、button | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Selfish fly 63](../../web/forms/galaxy-2208-aboalsim114-selfish-fly-63.html) | `DesignUI.mount(host, 'galaxy-2208')` | 片段自带 | form、input、button | 聚焦输入、指针悬停、点击按钮、观察动画 |
| [Dangerous badger 27](../../web/forms/galaxy-2209-ahkamboh-dangerous-badger-27.html) | `DesignUI.mount(host, 'galaxy-2209')` | [utilities.css](../../web/utilities.css) | form、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Chilly rattlesnake 8](../../web/forms/galaxy-2210-ahmed150up-chilly-rattlesnake-8.html) | `DesignUI.mount(host, 'galaxy-2210')` | 片段自带 | input、button | 聚焦输入、指针悬停、点击按钮 |
| [Fluffy robin 81](../../web/forms/galaxy-2211-ahmed150up-fluffy-robin-81.html) | `DesignUI.mount(host, 'galaxy-2211')` | 片段自带 | button、svg | 指针悬停、点击按钮、观察动画 |
| [Fuzzy mole 98](../../web/forms/galaxy-2212-ahmed150up-fuzzy-mole-98.html) | `DesignUI.mount(host, 'galaxy-2212')` | 片段自带 | form、label、input | 聚焦输入、指针悬停 |
| [Quiet goat 67](../../web/forms/galaxy-2213-ahmed150up-quiet-goat-67.html) | `DesignUI.mount(host, 'galaxy-2213')` | 片段自带 | button、svg | 指针悬停、点击按钮、观察动画 |
| [Tiny yak 9](../../web/forms/galaxy-2214-ahmed150up-tiny-yak-9.html) | `DesignUI.mount(host, 'galaxy-2214')` | 片段自带 | form、label、input | 聚焦输入、指针悬停 |
| [Empty pug 43](../../web/forms/galaxy-2215-akshat-patel28-empty-pug-43.html) | `DesignUI.mount(host, 'galaxy-2215')` | 片段自带 | form、svg、input、button、label | 切换选项、聚焦输入、点击按钮 |
| [Rare cobra 61](../../web/forms/galaxy-2216-akshat-patel28-rare-cobra-61.html) | `DesignUI.mount(host, 'galaxy-2216')` | 片段自带 | form、input、button、svg | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Tall owl 30](../../web/forms/galaxy-2217-alexmaracinaru-tall-owl-30.html) | `DesignUI.mount(host, 'galaxy-2217')` | 片段自带 | form、svg、label、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Fat cobra 72](../../web/forms/galaxy-2218-alexruix-fat-cobra-72.html) | `DesignUI.mount(host, 'galaxy-2218')` | 片段自带 | form、svg、input、button、a | 聚焦输入、指针悬停、点击按钮 |
| [Pink frog 31](../../web/forms/galaxy-2219-alexruix-pink-frog-31.html) | `DesignUI.mount(host, 'galaxy-2219')` | [utilities.css](../../web/utilities.css) | form、label、input、svg、a、button | 聚焦输入、点击按钮 |
| [Stupid lion 99](../../web/forms/galaxy-2220-alexruix-stupid-lion-99.html) | `DesignUI.mount(host, 'galaxy-2220')` | 片段自带 | input、form、label、button | 切换选项、聚焦输入、指针悬停、点击按钮 |
| [Tender badger 50](../../web/forms/galaxy-2221-alexruix-tender-badger-50.html) | `DesignUI.mount(host, 'galaxy-2221')` | 片段自带 | form、input、button、a | 聚焦输入、指针悬停、点击按钮 |
| [Chatty firefox 25](../../web/forms/galaxy-2222-ammarsaa-chatty-firefox-25.html) | `DesignUI.mount(host, 'galaxy-2222')` | 片段自带 | form、label、input、button、a | 聚焦输入、指针悬停、点击按钮、观察动画 |
| [Afraid cougar 9](../../web/forms/galaxy-2223-andrew-demchenk0-afraid-cougar-9.html) | `DesignUI.mount(host, 'galaxy-2223')` | 片段自带 | label、input、form、button | 切换选项、聚焦输入、按下并释放、点击按钮 |
| [Little treefrog 9](../../web/forms/galaxy-2224-andrew-demchenk0-little-treefrog-9.html) | `DesignUI.mount(host, 'galaxy-2224')` | 片段自带 | form、input、svg、button | 聚焦输入、按下并释放、点击按钮 |
| [Ordinary lizard 16](../../web/forms/galaxy-2225-andrew-demchenk0-ordinary-lizard-16.html) | `DesignUI.mount(host, 'galaxy-2225')` | 片段自带 | form、input、button | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Purple bird 74](../../web/forms/galaxy-2226-andrew-demchenk0-purple-bird-74.html) | `DesignUI.mount(host, 'galaxy-2226')` | 片段自带 | form、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Yellow cheetah 66](../../web/forms/galaxy-2227-andrew-demchenk0-yellow-cheetah-66.html) | `DesignUI.mount(host, 'galaxy-2227')` | 片段自带 | form、input、button | 聚焦输入、点击按钮 |
| [Dull mole 77](../../web/forms/galaxy-2228-bocikond-dull-mole-77.html) | `DesignUI.mount(host, 'galaxy-2228')` | 片段自带 | form、label、input、a | 聚焦输入、指针悬停 |
| [Average bear 68](../../web/forms/galaxy-2229-boryanakrasteva-average-bear-68.html) | `DesignUI.mount(host, 'galaxy-2229')` | 片段自带 | form、label、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Warm pig 33](../../web/forms/galaxy-2230-codebykay101-warm-pig-33.html) | `DesignUI.mount(host, 'galaxy-2230')` | 片段自带 | form、input、label、textarea、button | 聚焦输入、指针悬停、点击按钮 |
| [Sour rabbit 69](../../web/forms/galaxy-2231-csozidev-sour-rabbit-69.html) | `DesignUI.mount(host, 'galaxy-2231')` | 片段自带 | form、svg、input、a、button | 聚焦输入、指针悬停、点击按钮 |
| [Fuzzy insect 61](../../web/forms/galaxy-2232-doniaskima-fuzzy-insect-61.html) | `DesignUI.mount(host, 'galaxy-2232')` | [utilities.css](../../web/utilities.css) | a、svg、form、input、label、button | 切换选项、聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Heavy bobcat 84](../../web/forms/galaxy-2233-emmanuelh-dev-heavy-bobcat-84.html) | `DesignUI.mount(host, 'galaxy-2233')` | [utilities.css](../../web/utilities.css) | form、input、label、button | 聚焦输入、指针悬停、点击按钮 |
| [Bitter cow 59](../../web/forms/galaxy-2234-gharsh11032000-bitter-cow-59.html) | `DesignUI.mount(host, 'galaxy-2234')` | 片段自带 | form、label、input、textarea、button | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Funny badger 91](../../web/forms/galaxy-2235-gharsh11032000-funny-badger-91.html) | `DesignUI.mount(host, 'galaxy-2235')` | 片段自带 | form、label、input、button、a | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Nasty insect 66](../../web/forms/galaxy-2236-gharsh11032000-nasty-insect-66.html) | `DesignUI.mount(host, 'galaxy-2236')` | 片段自带 | button、svg、form、label、input、a | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Stale chipmunk 33](../../web/forms/galaxy-2237-glisovic01-stale-chipmunk-33.html) | `DesignUI.mount(host, 'galaxy-2237')` | 片段自带 | form、input、label、a | 聚焦输入、指针悬停、观察动画 |
| [Cuddly kangaroo 87](../../web/forms/galaxy-2238-guilhermeyohan-cuddly-kangaroo-87.html) | `DesignUI.mount(host, 'galaxy-2238')` | 片段自带 | form、label、input | 聚焦输入、指针悬停 |
| [Fresh newt 22](../../web/forms/galaxy-2239-guilhermeyohan-fresh-newt-22.html) | `DesignUI.mount(host, 'galaxy-2239')` | 片段自带 | input | 聚焦输入、指针悬停 |
| [Friendly walrus 55](../../web/forms/galaxy-2240-guilhermeyohan-friendly-walrus-55.html) | `DesignUI.mount(host, 'galaxy-2240')` | 片段自带 | form、label、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Warm mule 6](../../web/forms/galaxy-2241-guilhermeyohan-warm-mule-6.html) | `DesignUI.mount(host, 'galaxy-2241')` | 片段自带 | form、input、label、a | 聚焦输入、指针悬停、观察动画 |
| [Yellow badger 63](../../web/forms/galaxy-2242-guilhermeyohan-yellow-badger-63.html) | `DesignUI.mount(host, 'galaxy-2242')` | 片段自带 | form、label、input、button | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Silly moth 15](../../web/forms/galaxy-2243-izoxvl-silly-moth-15.html) | `DesignUI.mount(host, 'galaxy-2243')` | [utilities.css](../../web/utilities.css) | form、input、label、a、button | 切换选项、聚焦输入、指针悬停、点击按钮、观察动画 |
| [Slippery dragonfly 42](../../web/forms/galaxy-2244-izoxvl-slippery-dragonfly-42.html) | `DesignUI.mount(host, 'galaxy-2244')` | [utilities.css](../../web/utilities.css) | form、label、input、a、button | 切换选项、聚焦输入、指针悬停、点击按钮 |
| [Nice ladybug 64](../../web/forms/galaxy-2245-iamriishav-nice-ladybug-64.html) | `DesignUI.mount(host, 'galaxy-2245')` | 片段自带 | form、input、button、a | 聚焦输入、指针悬停、点击按钮 |
| [Light dolphin 75](../../web/forms/galaxy-2246-jack0237-light-dolphin-75.html) | `DesignUI.mount(host, 'galaxy-2246')` | 片段自带 | form、input、label、button | 聚焦输入、指针悬停、点击按钮 |
| [Foolish cow 14](../../web/forms/galaxy-2247-jeel-sardhara-foolish-cow-14.html) | `DesignUI.mount(host, 'galaxy-2247')` | 片段自带 | form、input、a、button、svg | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Tender husky 10](../../web/forms/galaxy-2248-kennyotsu-tender-husky-10.html) | `DesignUI.mount(host, 'galaxy-2248')` | 片段自带 | svg、form、input、button | 聚焦输入、指针悬停、按下并释放、点击按钮、观察动画 |
| [Average snake 9](../../web/forms/galaxy-2249-krlozcj-average-snake-9.html) | `DesignUI.mount(host, 'galaxy-2249')` | 片段自带 | input、form、label、button | 切换选项、聚焦输入、按下并释放、点击按钮 |
| [Angry lizard 63](../../web/forms/galaxy-2250-mi-series-angry-lizard-63.html) | `DesignUI.mount(host, 'galaxy-2250')` | 片段自带 | form、input、label、a | 切换选项、聚焦输入、指针悬停 |
| [Bad jellyfish 23](../../web/forms/galaxy-2251-mi-series-bad-jellyfish-23.html) | `DesignUI.mount(host, 'galaxy-2251')` | 片段自带 | form、input、textarea、button | 切换选项、聚焦输入、指针悬停、点击按钮 |
| [Blue mule 76](../../web/forms/galaxy-2252-mi-series-blue-mule-76.html) | `DesignUI.mount(host, 'galaxy-2252')` | 片段自带 | label、form、input、button | 聚焦输入、点击按钮 |
| [Funny husky 80](../../web/forms/galaxy-2253-mi-series-funny-husky-80.html) | `DesignUI.mount(host, 'galaxy-2253')` | 片段自带 | input、label、button | 切换选项、聚焦输入、指针悬停、点击按钮 |
| [Good walrus 42](../../web/forms/galaxy-2254-mi-series-good-walrus-42.html) | `DesignUI.mount(host, 'galaxy-2254')` | 片段自带 | form、label、input、select、button | 切换选项、聚焦输入、指针悬停、点击按钮 |
| [Spotty goose 56](../../web/forms/galaxy-2255-mi-series-spotty-goose-56.html) | `DesignUI.mount(host, 'galaxy-2255')` | 片段自带 | form、label、input、button、a | 聚焦输入、指针悬停、点击按钮 |
| [Big cougar 25](../../web/forms/galaxy-2256-mobinkakei-big-cougar-25.html) | `DesignUI.mount(host, 'galaxy-2256')` | [utilities.css](../../web/utilities.css) | input、label、svg、button、a | 切换选项、聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Bad hound 78](../../web/forms/galaxy-2257-nathann09-bad-hound-78.html) | `DesignUI.mount(host, 'galaxy-2257')` | 片段自带 | form、input、button、a | 聚焦输入、点击按钮 |
| [Breezy insect 15](../../web/forms/galaxy-2258-omar-alghaish-breezy-insect-15.html) | `DesignUI.mount(host, 'galaxy-2258')` | 片段自带 | form、input、button、a | 聚焦输入、指针悬停、点击按钮 |
| [Fluffy cougar 42](../../web/forms/galaxy-2259-omar-alghaish-fluffy-cougar-42.html) | `DesignUI.mount(host, 'galaxy-2259')` | 片段自带 | form、label、input、button | 聚焦输入、点击按钮 |
| [Odd badger 94](../../web/forms/galaxy-2260-rahilansari261-odd-badger-94.html) | `DesignUI.mount(host, 'galaxy-2260')` | 片段自带 | input、label、button | 聚焦输入、按下并释放、点击按钮 |
| [Pink bobcat 64](../../web/forms/galaxy-2261-reshades-pink-bobcat-64.html) | `DesignUI.mount(host, 'galaxy-2261')` | 片段自带 | form、input、button、svg | 聚焦输入、指针悬停、点击按钮、观察动画 |
| [Tiny monkey 43](../../web/forms/galaxy-2262-reshades-tiny-monkey-43.html) | `DesignUI.mount(host, 'galaxy-2262')` | 片段自带 | form、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Brave kangaroo 30](../../web/forms/galaxy-2263-roroland-brave-kangaroo-30.html) | `DesignUI.mount(host, 'galaxy-2263')` | 片段自带 | form、label、input、select、button | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Breezy liger 0](../../web/forms/galaxy-2264-sahilxkhadka-breezy-liger-0.html) | `DesignUI.mount(host, 'galaxy-2264')` | 片段自带 | form、input、button、a | 聚焦输入、指针悬停、点击按钮 |
| [Lucky insect 98](../../web/forms/galaxy-2265-sameer2malik-lucky-insect-98.html) | `DesignUI.mount(host, 'galaxy-2265')` | 片段自带 | form、input、a | 聚焦输入 |
| [Serious duck 16](../../web/forms/galaxy-2266-sameer2malik-serious-duck-16.html) | `DesignUI.mount(host, 'galaxy-2266')` | 片段自带 | form、input、label、a、button、svg | 聚焦输入、点击按钮 |
| [Cold lionfish 49](../../web/forms/galaxy-2267-satyamchaudharydev-cold-lionfish-49.html) | `DesignUI.mount(host, 'galaxy-2267')` | 片段自带 | input、button | 聚焦输入、指针悬停、点击按钮 |
| [Rotten bullfrog 69](../../web/forms/galaxy-2268-shadowmurphy-rotten-bullfrog-69.html) | `DesignUI.mount(host, 'galaxy-2268')` | 片段自带 | a、input、svg | 聚焦输入 |
| [Short elephant 64](../../web/forms/galaxy-2269-somshri16-short-elephant-64.html) | `DesignUI.mount(host, 'galaxy-2269')` | 片段自带 | form、label、input、textarea、button | 聚焦输入、指针悬停、点击按钮 |
| [Curvy yak 84](../../web/forms/galaxy-2270-sonex-icb-curvy-yak-84.html) | `DesignUI.mount(host, 'galaxy-2270')` | 片段自带 | input | 聚焦输入、指针悬停 |
| [Blue mouse 42](../../web/forms/galaxy-2271-themrsami-blue-mouse-42.html) | `DesignUI.mount(host, 'galaxy-2271')` | [utilities.css](../../web/utilities.css) | form、input、button、a | 聚焦输入、指针悬停、点击按钮 |
| [Brown ladybug 94](../../web/forms/galaxy-2272-themrsami-brown-ladybug-94.html) | `DesignUI.mount(host, 'galaxy-2272')` | [utilities.css](../../web/utilities.css) | form、input、label、select、a、button | 聚焦输入、指针悬停、点击按钮 |
| [Chatty goat 55](../../web/forms/galaxy-2273-themrsami-chatty-goat-55.html) | `DesignUI.mount(host, 'galaxy-2273')` | [utilities.css](../../web/utilities.css) | form、input、textarea、button | 聚焦输入、指针悬停、点击按钮 |
| [Clever badger 17](../../web/forms/galaxy-2274-themrsami-clever-badger-17.html) | `DesignUI.mount(host, 'galaxy-2274')` | [utilities.css](../../web/utilities.css) | form、input、select、textarea、button | 聚焦输入、指针悬停、点击按钮 |
| [Cuddly moth 67](../../web/forms/galaxy-2275-themrsami-cuddly-moth-67.html) | `DesignUI.mount(host, 'galaxy-2275')` | [utilities.css](../../web/utilities.css) | form、input、label、select、a、button | 聚焦输入、指针悬停、点击按钮 |
| [Curly cat 6](../../web/forms/galaxy-2276-themrsami-curly-cat-6.html) | `DesignUI.mount(host, 'galaxy-2276')` | [utilities.css](../../web/utilities.css) | form、input、button、a | 聚焦输入、指针悬停、点击按钮 |
| [Fast termite 60](../../web/forms/galaxy-2277-themrsami-fast-termite-60.html) | `DesignUI.mount(host, 'galaxy-2277')` | [utilities.css](../../web/utilities.css) | form、label、input、button | 切换选项、聚焦输入、指针悬停、点击按钮 |
| [Friendly firefox 52](../../web/forms/galaxy-2278-themrsami-friendly-firefox-52.html) | `DesignUI.mount(host, 'galaxy-2278')` | [utilities.css](../../web/utilities.css) | label、input、select、button、svg、a | 聚焦输入、指针悬停、点击按钮 |
| [Green lionfish 48](../../web/forms/galaxy-2279-themrsami-green-lionfish-48.html) | `DesignUI.mount(host, 'galaxy-2279')` | [utilities.css](../../web/utilities.css) | svg、input、a | 聚焦输入、指针悬停 |
| [Happy dingo 51](../../web/forms/galaxy-2280-themrsami-happy-dingo-51.html) | `DesignUI.mount(host, 'galaxy-2280')` | [utilities.css](../../web/utilities.css) | form、input、label、a、button | 切换选项、聚焦输入、指针悬停、点击按钮 |
| [Hard treefrog 45](../../web/forms/galaxy-2281-themrsami-hard-treefrog-45.html) | `DesignUI.mount(host, 'galaxy-2281')` | [utilities.css](../../web/utilities.css) | svg、input、a、select、label、button | 切换选项、聚焦输入、指针悬停、点击按钮 |
| [Light starfish 59](../../web/forms/galaxy-2282-themrsami-light-starfish-59.html) | `DesignUI.mount(host, 'galaxy-2282')` | [utilities.css](../../web/utilities.css) | form、input、label、a、button | 切换选项、聚焦输入、指针悬停、点击按钮 |
| [Nasty robin 70](../../web/forms/galaxy-2283-themrsami-nasty-robin-70.html) | `DesignUI.mount(host, 'galaxy-2283')` | [utilities.css](../../web/utilities.css) | label、input、select、button、svg、a | 聚焦输入、指针悬停、点击按钮 |
| [Orange cat 97](../../web/forms/galaxy-2284-themrsami-orange-cat-97.html) | `DesignUI.mount(host, 'galaxy-2284')` | [utilities.css](../../web/utilities.css) | form、input、button、a | 聚焦输入、指针悬停、点击按钮、观察动画 |
| [Orange impala 97](../../web/forms/galaxy-2285-themrsami-orange-impala-97.html) | `DesignUI.mount(host, 'galaxy-2285')` | [utilities.css](../../web/utilities.css) | svg、label、input、a、button | 聚焦输入、指针悬停、点击按钮 |
| [Ordinary shrimp 82](../../web/forms/galaxy-2286-themrsami-ordinary-shrimp-82.html) | `DesignUI.mount(host, 'galaxy-2286')` | [utilities.css](../../web/utilities.css) | form、input、textarea、button | 聚焦输入、指针悬停、点击按钮 |
| [Pink turtle 25](../../web/forms/galaxy-2287-themrsami-pink-turtle-25.html) | `DesignUI.mount(host, 'galaxy-2287')` | [utilities.css](../../web/utilities.css) | svg、label、input、a、button | 聚焦输入、指针悬停、点击按钮 |
| [Proud fireant 91](../../web/forms/galaxy-2288-themrsami-proud-fireant-91.html) | `DesignUI.mount(host, 'galaxy-2288')` | [utilities.css](../../web/utilities.css) | form、input、textarea、button | 聚焦输入、指针悬停、点击按钮 |
| [Smart wasp 13](../../web/forms/galaxy-2289-themrsami-smart-wasp-13.html) | `DesignUI.mount(host, 'galaxy-2289')` | [utilities.css](../../web/utilities.css) | form、input、textarea、button | 聚焦输入、指针悬停、点击按钮 |
| [Strong rat 23](../../web/forms/galaxy-2290-themrsami-strong-rat-23.html) | `DesignUI.mount(host, 'galaxy-2290')` | [utilities.css](../../web/utilities.css) | label、input、textarea、button | 聚焦输入、指针悬停、点击按钮 |
| [Stupid stingray 40](../../web/forms/galaxy-2291-themrsami-stupid-stingray-40.html) | `DesignUI.mount(host, 'galaxy-2291')` | [utilities.css](../../web/utilities.css) | label、input、textarea、select、button | 聚焦输入、指针悬停、点击按钮 |
| [Tame bear 4](../../web/forms/galaxy-2292-themrsami-tame-bear-4.html) | `DesignUI.mount(host, 'galaxy-2292')` | [utilities.css](../../web/utilities.css) | label、input、textarea、select、button | 聚焦输入、指针悬停、点击按钮 |
| [Tasty bat 81](../../web/forms/galaxy-2293-themrsami-tasty-bat-81.html) | `DesignUI.mount(host, 'galaxy-2293')` | [utilities.css](../../web/utilities.css) | label、input、textarea、button | 聚焦输入、指针悬停、点击按钮 |
| [Terrible yak 72](../../web/forms/galaxy-2294-themrsami-terrible-yak-72.html) | `DesignUI.mount(host, 'galaxy-2294')` | [utilities.css](../../web/utilities.css) | form、input、select、textarea、button | 聚焦输入、指针悬停、点击按钮 |
| [Wicked insect 95](../../web/forms/galaxy-2295-themrsami-wicked-insect-95.html) | `DesignUI.mount(host, 'galaxy-2295')` | [utilities.css](../../web/utilities.css) | form、label、input、textarea、button | 聚焦输入、指针悬停、点击按钮 |
| [Dull dragonfly 5](../../web/forms/galaxy-2296-vinodjangid07-dull-dragonfly-5.html) | `DesignUI.mount(host, 'galaxy-2296')` | 片段自带 | form、label、svg、input | 聚焦输入、指针悬停 |
| [Horrible warthog 14](../../web/forms/galaxy-2297-vinodjangid07-horrible-warthog-14.html) | `DesignUI.mount(host, 'galaxy-2297')` | 片段自带 | form、svg、input、button、a | 聚焦输入、指针悬停、点击按钮 |
| [Lazy lionfish 15](../../web/forms/galaxy-2298-vinodjangid07-lazy-lionfish-15.html) | `DesignUI.mount(host, 'galaxy-2298')` | 片段自带 | form、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Ordinary stingray 51](../../web/forms/galaxy-2299-vinodjangid07-ordinary-stingray-51.html) | `DesignUI.mount(host, 'galaxy-2299')` | 片段自带 | form、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Splendid bat 9](../../web/forms/galaxy-2300-vinodjangid07-splendid-bat-9.html) | `DesignUI.mount(host, 'galaxy-2300')` | 片段自带 | form、svg、input、button、a | 聚焦输入、指针悬停、点击按钮 |
| [Sharp penguin 54](../../web/forms/galaxy-2301-vishal2231179-sharp-penguin-54.html) | `DesignUI.mount(host, 'galaxy-2301')` | 片段自带 | form、input、a、button | 聚焦输入、指针悬停、点击按钮 |
| [Angry shrimp 34](../../web/forms/galaxy-2302-zanina-yassine-angry-shrimp-34.html) | `DesignUI.mount(host, 'galaxy-2302')` | 片段自带 | form、button、svg、label、input | 聚焦输入、指针悬停、点击按钮 |
| [Bad cat 10](../../web/forms/galaxy-2303-zanina-yassine-bad-cat-10.html) | `DesignUI.mount(host, 'galaxy-2303')` | 片段自带 | form、label、button、svg | 指针悬停、点击按钮 |
| [Light dragonfly 12](../../web/forms/galaxy-2304-zanina-yassine-light-dragonfly-12.html) | `DesignUI.mount(host, 'galaxy-2304')` | 片段自带 | form、label、svg、input、button | 聚焦输入、点击按钮 |
| [Quiet turkey 90](../../web/forms/galaxy-2305-zanina-yassine-quiet-turkey-90.html) | `DesignUI.mount(host, 'galaxy-2305')` | 片段自带 | button、svg、textarea | 聚焦输入、指针悬停、点击按钮、观察动画 |
| [Warm bulldog 97](../../web/forms/galaxy-2306-zanina-yassine-warm-bulldog-97.html) | `DesignUI.mount(host, 'galaxy-2306')` | 片段自带 | label、svg、button、form、input | 聚焦输入、点击按钮 |
| [Yellow jellyfish 91](../../web/forms/galaxy-2307-zanina-yassine-yellow-jellyfish-91.html) | `DesignUI.mount(host, 'galaxy-2307')` | 片段自带 | form、svg、label、input、button | 聚焦输入、点击按钮 |
| [Soft rabbit 58](../../web/forms/galaxy-2308-zombie223-soft-rabbit-58.html) | `DesignUI.mount(host, 'galaxy-2308')` | 片段自带 | form、input、label、button | 聚焦输入、点击按钮、观察动画 |
