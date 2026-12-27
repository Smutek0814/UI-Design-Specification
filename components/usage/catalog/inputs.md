# 输入

[分类目录](README.md) · [接入步骤](../../../docs/组件选型.md)

提供名称、初值、约束和错误关联。保留输入法组合与粘贴行为。

先加载构建目录的 index.js，host 为有尺寸的容器。挂载时自动加载表中样式。直接移植源码时先引入对应 CSS，再绑定业务行为。Lucian 试用步骤取自原始说明，Galaxy 根据标记和状态样式列出试用动作。动态生成的内容及业务回调请查看源码。

| 源码 | 挂载示例 | 样式依赖 | 标记与脚本 | 试用步骤 |
|---|---|---|---|---|
| [Notched floating label field](../../web/inputs/lucian-025-notched-floating-label-field.html) | `DesignUI.mount(host, 'lucian-025')` | [base.css](../../web/base.css) | input、label、svg、button、script | Type into the email field. Leave it with an invalid address to see the error |
| [6-digit code input](../../web/inputs/lucian-026-6-digit-code-input.html) | `DesignUI.mount(host, 'lucian-026')` | [base.css](../../web/base.css) | svg、input、script | Type 482915 for success; any other code shows the failure flow. Paste and Backspace work too |
| [Expanding top-bar search](../../web/inputs/lucian-027-expanding-top-bar-search.html) | `DesignUI.mount(host, 'lucian-027')` | [base.css](../../web/base.css) | a、button、svg、input、script | Press the magnifier and type “Motion” or “Color”. Use the up and down arrows to choose and Esc to close |
| [Auto-growing reply box](../../web/inputs/lucian-028-auto-growing-reply-box.html) | `DesignUI.mount(host, 'lucian-028')` | [base.css](../../web/base.css) | textarea、button、svg、script | Write a long reply. Past 140 characters the Post button is blocked |
| [Colored tag input](../../web/inputs/lucian-029-colored-tag-input.html) | `DesignUI.mount(host, 'lucian-029')` | [base.css](../../web/base.css) | input、script、svg | Type a word in the field and press Enter. Try the suggestion chips below too |
| [Date range calendar](../../web/inputs/lucian-030-date-range-calendar.html) | `DesignUI.mount(host, 'lucian-030')` | [base.css](../../web/base.css) | button、svg、script | Press a check-in date, move the cursor, then press a check-out date. Arrow keys move between dates too |
| [Custom select listbox](../../web/inputs/lucian-031-custom-select-listbox.html) | `DesignUI.mount(host, 'lucian-031')` | [base.css](../../web/base.css) | button、svg、script | Press the language field and pick another language. With a keyboard, open it with Enter and move with the arrow keys |
| [Drag-and-drop upload](../../web/inputs/lucian-032-drag-and-drop-upload.html) | `DesignUI.mount(host, 'lucian-032')` | [base.css](../../web/base.css) | button、svg、input、script | Drop files in or press the area to choose them. Try Retry on the failed file too |
| [Inline title editing](../../web/inputs/lucian-033-inline-title-editing.html) | `DesignUI.mount(host, 'lucian-033')` | [base.css](../../web/base.css) | button、svg、input、script | Press the title or the pencil icon to edit it. Enter saves, Esc cancels |
| [Airport autocomplete](../../web/inputs/lucian-034-airport-autocomplete.html) | `DesignUI.mount(host, 'lucian-034')` | [base.css](../../web/base.css) | label、svg、input、script | Type “To”, “O” or “Ba”. Tab completes; arrow keys and Enter choose |
| [Money transfer amount](../../web/inputs/lucian-035-money-transfer-amount.html) | `DesignUI.mount(host, 'lucian-035')` | [base.css](../../web/base.css) | input、button、script | Type an amount or press the chips below. Try going over the balance |
| [Password strength meter](../../web/inputs/lucian-036-password-strength-meter.html) | `DesignUI.mount(host, 'lucian-036')` | [base.css](../../web/base.css) | label、input、button、svg、script | Add or remove symbols in the password field. The eye icon toggles visibility |
| [Search autocomplete](../../web/inputs/lucian-429-search-autocomplete.html) | `DesignUI.mount(host, 'lucian-429')` | [base.css](../../web/base.css) | label、svg、input、script | Type “desi”, then choose with ↑↓ and Enter |
| [Searchable assignee select](../../web/inputs/lucian-430-searchable-assignee-select.html) | `DesignUI.mount(host, 'lucian-430')` | [base.css](../../web/base.css) | button、svg、label、input、script | Pick someone from the list, or type a name in the search field. ↑↓ and Enter work too |
| [Date picker](../../web/inputs/lucian-431-date-picker.html) | `DesignUI.mount(host, 'lucian-431')` | [base.css](../../web/base.css) | button、svg、script | Tap a few days and move to next month with the arrows. Arrow keys work too |
| [File upload](../../web/inputs/lucian-432-file-upload.html) | `DesignUI.mount(host, 'lucian-432')` | [base.css](../../web/base.css) | svg、button、input、script | Drag a file in, or click to choose one |
| [Mention picker](../../web/inputs/lucian-451-mention-picker.html) | `DesignUI.mount(host, 'lucian-451')` | [base.css](../../web/base.css) | textarea、button、svg、script | Type @ and the first letters of a name |
| [AI prompt box](../../web/inputs/lucian-452-ai-prompt-box.html) | `DesignUI.mount(host, 'lucian-452')` | [base.css](../../web/base.css) | textarea、button、svg、script | Write a question, then press Enter or the send button |
| [Ghost suggestion](../../web/inputs/lucian-456-ghost-suggestion.html) | `DesignUI.mount(host, 'lucian-456')` | [base.css](../../web/base.css) | textarea、script | Pause while writing, then press Tab to accept or Esc to dismiss |
| [Emoji picker](../../web/inputs/lucian-477-emoji-picker.html) | `DesignUI.mount(host, 'lucian-477')` | [base.css](../../web/base.css) | label、svg、input、button、script | Hover the emoji and pick one. You can switch tabs or search as well |
| [Calm baboon 55](../../web/inputs/galaxy-2309-0xnihilism-calm-baboon-55.html) | `DesignUI.mount(host, 'galaxy-2309')` | 片段自带 | input、label | 聚焦输入、观察动画 |
| [Silly quail 9](../../web/inputs/galaxy-2310-0xnihilism-silly-quail-9.html) | `DesignUI.mount(host, 'galaxy-2310')` | 片段自带 | input | 聚焦输入、指针悬停、观察动画 |
| [Wise lizard 57](../../web/inputs/galaxy-2311-0xnihilism-wise-lizard-57.html) | `DesignUI.mount(host, 'galaxy-2311')` | 片段自带 | button、svg、input | 聚焦输入、指针悬停、点击按钮 |
| [Pretty frog 15](../../web/inputs/galaxy-2312-1osm-pretty-frog-15.html) | `DesignUI.mount(host, 'galaxy-2312')` | 片段自带 | input、svg | 聚焦输入、指针悬停 |
| [Fuzzy liger 17](../../web/inputs/galaxy-2313-akaspidey01-fuzzy-liger-17.html) | `DesignUI.mount(host, 'galaxy-2313')` | [utilities.css](../../web/utilities.css) | input、button、svg | 聚焦输入、指针悬停、点击按钮 |
| [Fresh bear 10](../../web/inputs/galaxy-2314-arush221617-fresh-bear-10.html) | `DesignUI.mount(host, 'galaxy-2314')` | [utilities.css](../../web/utilities.css) | form、label、svg、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Afraid yak 99](../../web/inputs/galaxy-2315-abanoubmagdy1-afraid-yak-99.html) | `DesignUI.mount(host, 'galaxy-2315')` | 片段自带 | input、label | 聚焦输入 |
| [Moody vampirebat 6](../../web/inputs/galaxy-2316-adamsco51-moody-vampirebat-6.html) | `DesignUI.mount(host, 'galaxy-2316')` | 片段自带 | input、svg、button | 聚焦输入、点击按钮 |
| [Afraid rattlesnake 2](../../web/inputs/galaxy-2317-admin12121-afraid-rattlesnake-2.html) | `DesignUI.mount(host, 'galaxy-2317')` | 片段自带 | input、svg | 切换选项、聚焦输入、指针悬停 |
| [Dry mouse 37](../../web/inputs/galaxy-2318-akshdeep74644-dry-mouse-37.html) | `DesignUI.mount(host, 'galaxy-2318')` | 片段自带 | input、label | 聚焦输入、观察动画 |
| [Itchy turtle 76](../../web/inputs/galaxy-2319-akshdeep74644-itchy-turtle-76.html) | `DesignUI.mount(host, 'galaxy-2319')` | 片段自带 | input、label | 聚焦输入、观察动画 |
| [Tough ape 65](../../web/inputs/galaxy-2320-alanav29-tough-ape-65.html) | `DesignUI.mount(host, 'galaxy-2320')` | 片段自带 | input、label | 聚焦输入 |
| [Chatty snake 44](../../web/inputs/galaxy-2321-alaner-xs-chatty-snake-44.html) | `DesignUI.mount(host, 'galaxy-2321')` | 片段自带 | input | 聚焦输入、指针悬停 |
| [Red tiger 4](../../web/inputs/galaxy-2322-alaner-xs-red-tiger-4.html) | `DesignUI.mount(host, 'galaxy-2322')` | 片段自带 | input | 聚焦输入 |
| [Honest goat 49](../../web/inputs/galaxy-2323-alien14k-honest-goat-49.html) | `DesignUI.mount(host, 'galaxy-2323')` | 片段自带 | input、label | 聚焦输入 |
| [Slippery fly 8](../../web/inputs/galaxy-2324-allyhere-slippery-fly-8.html) | `DesignUI.mount(host, 'galaxy-2324')` | 片段自带 | input、label | 聚焦输入 |
| [Weak donkey 85](../../web/inputs/galaxy-2325-amit-dasit-weak-donkey-85.html) | `DesignUI.mount(host, 'galaxy-2325')` | 片段自带 | input、label | 聚焦输入 |
| [Ordinary wombat 53](../../web/inputs/galaxy-2326-amine-maker-ordinary-wombat-53.html) | `DesignUI.mount(host, 'galaxy-2326')` | 片段自带 | input、label | 聚焦输入 |
| [Splendid zebra 21](../../web/inputs/galaxy-2327-amruthlp12-splendid-zebra-21.html) | `DesignUI.mount(host, 'galaxy-2327')` | 片段自带 | svg、input、button | 聚焦输入、点击按钮 |
| [Terrible owl 47](../../web/inputs/galaxy-2328-anas92876-terrible-owl-47.html) | `DesignUI.mount(host, 'galaxy-2328')` | 片段自带 | input | 聚焦输入 |
| [Kind treefrog 34](../../web/inputs/galaxy-2329-atharvamistry-kind-treefrog-34.html) | `DesignUI.mount(host, 'galaxy-2329')` | [utilities.css](../../web/utilities.css) | input | 聚焦输入 |
| [Lazy mole 46](../../web/inputs/galaxy-2330-atharvamistry-lazy-mole-46.html) | `DesignUI.mount(host, 'galaxy-2330')` | [utilities.css](../../web/utilities.css) | label、input、svg | 聚焦输入 |
| [Black tiger 82](../../web/inputs/galaxy-2331-blackisplay-black-tiger-82.html) | `DesignUI.mount(host, 'galaxy-2331')` | 片段自带 | input | 聚焦输入 |
| [Afraid eel 42](../../web/inputs/galaxy-2332-bodyhc-afraid-eel-42.html) | `DesignUI.mount(host, 'galaxy-2332')` | 片段自带 | input、button | 聚焦输入、指针悬停、点击按钮 |
| [Plastic dodo 97](../../web/inputs/galaxy-2333-bodyhc-plastic-dodo-97.html) | `DesignUI.mount(host, 'galaxy-2333')` | 片段自带 | input | 聚焦输入、指针悬停 |
| [Rotten dolphin 78](../../web/inputs/galaxy-2334-burgisimon-rotten-dolphin-78.html) | `DesignUI.mount(host, 'galaxy-2334')` | 片段自带 | input | 聚焦输入、指针悬停 |
| [Fat donkey 71](../../web/inputs/galaxy-2335-christardev-fat-donkey-71.html) | `DesignUI.mount(host, 'galaxy-2335')` | 片段自带 | input | 聚焦输入、指针悬停 |
| [Purple moose 3](../../web/inputs/galaxy-2336-cksunandh-purple-moose-3.html) | `DesignUI.mount(host, 'galaxy-2336')` | 片段自带 | input | 聚焦输入 |
| [Honest fox 62](../../web/inputs/galaxy-2337-clawhack1-honest-fox-62.html) | `DesignUI.mount(host, 'galaxy-2337')` | 片段自带 | input、label | 聚焦输入 |
| [Lazy frog 59](../../web/inputs/galaxy-2338-cobp-lazy-frog-59.html) | `DesignUI.mount(host, 'galaxy-2338')` | 片段自带 | label、svg、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Silent earwig 98](../../web/inputs/galaxy-2339-codewithvinay-silent-earwig-98.html) | `DesignUI.mount(host, 'galaxy-2339')` | 片段自带 | input | 聚焦输入 |
| [Itchy elephant 39](../../web/inputs/galaxy-2340-cornerstone-04-itchy-elephant-39.html) | `DesignUI.mount(host, 'galaxy-2340')` | 片段自带 | input | 聚焦输入 |
| [Witty mouse 32](../../web/inputs/galaxy-2341-cybercom682-witty-mouse-32.html) | `DesignUI.mount(host, 'galaxy-2341')` | 片段自带 | input | 聚焦输入、指针悬停 |
| [Hard quail 33](../../web/inputs/galaxy-2342-darlley-hard-quail-33.html) | `DesignUI.mount(host, 'galaxy-2342')` | 片段自带 | svg | 核对静态布局与内容 |
| [Purple badger 78](../../web/inputs/galaxy-2343-darlley-purple-badger-78.html) | `DesignUI.mount(host, 'galaxy-2343')` | 片段自带 | svg | 核对静态布局与内容 |
| [Foolish panda 69](../../web/inputs/galaxy-2344-dellbee-foolish-panda-69.html) | `DesignUI.mount(host, 'galaxy-2344')` | 片段自带 | input、label | 聚焦输入 |
| [Young ladybug 43](../../web/inputs/galaxy-2345-denon761-young-ladybug-43.html) | `DesignUI.mount(host, 'galaxy-2345')` | [utilities.css](../../web/utilities.css) | input、button、svg | 聚焦输入、点击按钮 |
| [Yellow goat 19](../../web/inputs/galaxy-2346-desarrollo3hq5-yellow-goat-19.html) | `DesignUI.mount(host, 'galaxy-2346')` | [utilities.css](../../web/utilities.css) | svg、input | 聚焦输入 |
| [Sour quail 63](../../web/inputs/galaxy-2347-echeverriajesus-sour-quail-63.html) | `DesignUI.mount(host, 'galaxy-2347')` | [utilities.css](../../web/utilities.css) | label、input | 聚焦输入 |
| [Itchy squid 77](../../web/inputs/galaxy-2348-eddybel-itchy-squid-77.html) | `DesignUI.mount(host, 'galaxy-2348')` | 片段自带 | label、input | 聚焦输入、指针悬停 |
| [Rare baboon 42](../../web/inputs/galaxy-2349-eddybel-rare-baboon-42.html) | `DesignUI.mount(host, 'galaxy-2349')` | 片段自带 | button、svg、input | 聚焦输入、指针悬停、点击按钮 |
| [Curvy fly 31](../../web/inputs/galaxy-2350-erzenxz-curvy-fly-31.html) | `DesignUI.mount(host, 'galaxy-2350')` | 片段自带 | input | 聚焦输入 |
| [Horrible rattlesnake 14](../../web/inputs/galaxy-2351-erzenxz-horrible-rattlesnake-14.html) | `DesignUI.mount(host, 'galaxy-2351')` | 片段自带 | input | 聚焦输入、指针悬停、按下并释放 |
| [Proud mule 71](../../web/inputs/galaxy-2352-fadhilmagass-proud-mule-71.html) | `DesignUI.mount(host, 'galaxy-2352')` | 片段自带 | svg、input | 聚焦输入、观察动画 |
| [Mean stingray 9](../../web/inputs/galaxy-2353-g4b413l-mean-stingray-9.html) | `DesignUI.mount(host, 'galaxy-2353')` | 片段自带 | input、label | 聚焦输入、观察动画 |
| [Average snail 50](../../web/inputs/galaxy-2354-galahhad-average-snail-50.html) | `DesignUI.mount(host, 'galaxy-2354')` | 片段自带 | input | 聚焦输入、观察动画 |
| [Breezy wolverine 23](../../web/inputs/galaxy-2355-galahhad-breezy-wolverine-23.html) | `DesignUI.mount(host, 'galaxy-2355')` | 片段自带 | label、input、svg | 聚焦输入、指针悬停、按下并释放 |
| [Happy dodo 17](../../web/inputs/galaxy-2356-galahhad-happy-dodo-17.html) | `DesignUI.mount(host, 'galaxy-2356')` | 片段自带 | label、input、svg | 聚焦输入、指针悬停 |
| [Lovely termite 57](../../web/inputs/galaxy-2357-galahhad-lovely-termite-57.html) | `DesignUI.mount(host, 'galaxy-2357')` | 片段自带 | label、input、svg | 聚焦输入、指针悬停 |
| [Nasty robin 22](../../web/inputs/galaxy-2358-galahhad-nasty-robin-22.html) | `DesignUI.mount(host, 'galaxy-2358')` | 片段自带 | input、label | 切换选项、聚焦输入、指针悬停 |
| [Shaggy cheetah 41](../../web/inputs/galaxy-2359-gautammsharma-shaggy-cheetah-41.html) | `DesignUI.mount(host, 'galaxy-2359')` | 片段自带 | input、button、svg | 聚焦输入、指针悬停、点击按钮 |
| [Lovely firefox 67](../../web/inputs/galaxy-2360-harsha2lucky-lovely-firefox-67.html) | `DesignUI.mount(host, 'galaxy-2360')` | 片段自带 | form、label、input | 聚焦输入、观察动画 |
| [Bright moose 63](../../web/inputs/galaxy-2361-itskrish01-bright-moose-63.html) | `DesignUI.mount(host, 'galaxy-2361')` | [utilities.css](../../web/utilities.css) | svg、input | 聚焦输入、指针悬停 |
| [Serious lionfish 75](../../web/inputs/galaxy-2362-jaareet-serious-lionfish-75.html) | `DesignUI.mount(host, 'galaxy-2362')` | 片段自带 | input | 聚焦输入、指针悬停 |
| [Giant goat 55](../../web/inputs/galaxy-2363-javierrocadev-giant-goat-55.html) | `DesignUI.mount(host, 'galaxy-2363')` | [utilities.css](../../web/utilities.css) | input | 聚焦输入 |
| [Nasty jellyfish 18](../../web/inputs/galaxy-2364-javierrocadev-nasty-jellyfish-18.html) | `DesignUI.mount(host, 'galaxy-2364')` | [utilities.css](../../web/utilities.css) | svg、select | 指针悬停 |
| [Loud rattlesnake 53](../../web/inputs/galaxy-2365-jayramoliya-loud-rattlesnake-53.html) | `DesignUI.mount(host, 'galaxy-2365')` | 片段自带 | input | 聚焦输入 |
| [Bitter octopus 23](../../web/inputs/galaxy-2366-jaydipprajapati1910-bitter-octopus-23.html) | `DesignUI.mount(host, 'galaxy-2366')` | 片段自带 | input | 聚焦输入 |
| [Black impala 70](../../web/inputs/galaxy-2367-jaydipprajapati1910-black-impala-70.html) | `DesignUI.mount(host, 'galaxy-2367')` | 片段自带 | input | 聚焦输入 |
| [Foolish liger 62](../../web/inputs/galaxy-2368-jaydipprajapati1910-foolish-liger-62.html) | `DesignUI.mount(host, 'galaxy-2368')` | 片段自带 | svg、input | 聚焦输入 |
| [Shaggy wasp 51](../../web/inputs/galaxy-2369-jaydipprajapati1910-shaggy-wasp-51.html) | `DesignUI.mount(host, 'galaxy-2369')` | 片段自带 | input | 聚焦输入 |
| [Shy turkey 95](../../web/inputs/galaxy-2370-jaydipprajapati1910-shy-turkey-95.html) | `DesignUI.mount(host, 'galaxy-2370')` | 片段自带 | input | 聚焦输入 |
| [Fresh emu 37](../../web/inputs/galaxy-2371-jules-gitclerc-fresh-emu-37.html) | `DesignUI.mount(host, 'galaxy-2371')` | [utilities.css](../../web/utilities.css) | input、svg | 聚焦输入 |
| [Red bear 19](../../web/inputs/galaxy-2372-jules-gitclerc-red-bear-19.html) | `DesignUI.mount(host, 'galaxy-2372')` | [utilities.css](../../web/utilities.css) | input、svg | 聚焦输入 |
| [Curvy earwig 22](../../web/inputs/galaxy-2373-lakshay-art-curvy-earwig-22.html) | `DesignUI.mount(host, 'galaxy-2373')` | 片段自带 | input、svg | 聚焦输入、指针悬停、观察动画 |
| [Little bulldog 27](../../web/inputs/galaxy-2374-leonkohli-little-bulldog-27.html) | `DesignUI.mount(host, 'galaxy-2374')` | 片段自带 | input、svg | 聚焦输入 |
| [Silly dragonfly 82](../../web/inputs/galaxy-2375-leonkohli-silly-dragonfly-82.html) | `DesignUI.mount(host, 'galaxy-2375')` | 片段自带 | svg、input、button | 聚焦输入、指针悬停、点击按钮、观察动画 |
| [Rotten bullfrog 77](../../web/inputs/galaxy-2376-li-deheng-rotten-bullfrog-77.html) | `DesignUI.mount(host, 'galaxy-2376')` | 片段自带 | input、button、svg | 聚焦输入、指针悬停、点击按钮 |
| [Stupid jellyfish 61](../../web/inputs/galaxy-2377-li-deheng-stupid-jellyfish-61.html) | `DesignUI.mount(host, 'galaxy-2377')` | 片段自带 | input、label、button、svg | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Tiny chicken 50](../../web/inputs/galaxy-2378-li-deheng-tiny-chicken-50.html) | `DesignUI.mount(host, 'galaxy-2378')` | 片段自带 | input、label、button、svg | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Spicy gecko 96](../../web/inputs/galaxy-2379-lightandy1-spicy-gecko-96.html) | `DesignUI.mount(host, 'galaxy-2379')` | 片段自带 | input | 聚焦输入、指针悬停 |
| [Tidy pig 67](../../web/inputs/galaxy-2380-lightandy1-tidy-pig-67.html) | `DesignUI.mount(host, 'galaxy-2380')` | 片段自带 | svg、input | 聚焦输入、指针悬停、按下并释放 |
| [Blue ape 11](../../web/inputs/galaxy-2381-lucaasbre-blue-ape-11.html) | `DesignUI.mount(host, 'galaxy-2381')` | 片段自带 | input、label | 聚焦输入 |
| [Thin sheep 13](../../web/inputs/galaxy-2382-maximinodotpy-thin-sheep-13.html) | `DesignUI.mount(host, 'galaxy-2382')` | 片段自带 | input、label | 聚焦输入 |
| [Selfish parrot 52](../../web/inputs/galaxy-2383-mhyar-nsi-selfish-parrot-52.html) | `DesignUI.mount(host, 'galaxy-2383')` | 片段自带 | input | 聚焦输入 |
| [Grumpy horse 85](../../web/inputs/galaxy-2384-mijailvillegas-grumpy-horse-85.html) | `DesignUI.mount(host, 'galaxy-2384')` | 片段自带 | form、input、button | 聚焦输入、指针悬停、点击按钮、观察动画 |
| [Shaggy husky 62](../../web/inputs/galaxy-2385-mijailvillegas-shaggy-husky-62.html) | `DesignUI.mount(host, 'galaxy-2385')` | 片段自带 | svg、input、button | 聚焦输入、指针悬停、按下并释放、点击按钮、观察动画 |
| [Neat bear 54](../../web/inputs/galaxy-2386-minka1902-neat-bear-54.html) | `DesignUI.mount(host, 'galaxy-2386')` | 片段自带 | input、label | 聚焦输入 |
| [Strange insect 92](../../web/inputs/galaxy-2387-mythsoul-strange-insect-92.html) | `DesignUI.mount(host, 'galaxy-2387')` | 片段自带 | svg、input | 聚焦输入、指针悬停、观察动画 |
| [Calm panda 30](../../web/inputs/galaxy-2388-na3ar-17-calm-panda-30.html) | `DesignUI.mount(host, 'galaxy-2388')` | [utilities.css](../../web/utilities.css) | input | 聚焦输入 |
| [Selfish dragon 54](../../web/inputs/galaxy-2389-na3ar-17-selfish-dragon-54.html) | `DesignUI.mount(host, 'galaxy-2389')` | 片段自带 | label、svg、input | 聚焦输入 |
| [Chatty cat 54](../../web/inputs/galaxy-2390-oncloud125252-chatty-cat-54.html) | `DesignUI.mount(host, 'galaxy-2390')` | 片段自带 | svg、input | 聚焦输入 |
| [Ugly penguin 43](../../web/inputs/galaxy-2391-onlycodechannel-ugly-penguin-43.html) | `DesignUI.mount(host, 'galaxy-2391')` | 片段自带 | input、button、svg | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Swift warthog 78](../../web/inputs/galaxy-2392-phandangkhoa96-swift-warthog-78.html) | `DesignUI.mount(host, 'galaxy-2392')` | 片段自带 | svg、input、button | 聚焦输入、指针悬停、点击按钮、观察动画 |
| [Tame sloth 39](../../web/inputs/galaxy-2393-praashoo7-tame-sloth-39.html) | `DesignUI.mount(host, 'galaxy-2393')` | 片段自带 | input | 聚焦输入 |
| [Bitter bulldog 63](../../web/inputs/galaxy-2394-priyanshugupta28-bitter-bulldog-63.html) | `DesignUI.mount(host, 'galaxy-2394')` | 片段自带 | label、input | 聚焦输入、观察动画 |
| [Bright swan 54](../../web/inputs/galaxy-2395-priyanshugupta28-bright-swan-54.html) | `DesignUI.mount(host, 'galaxy-2395')` | 片段自带 | input | 聚焦输入 |
| [Hungry otter 56](../../web/inputs/galaxy-2396-priyanshugupta28-hungry-otter-56.html) | `DesignUI.mount(host, 'galaxy-2396')` | 片段自带 | input、label | 切换选项、聚焦输入 |
| [Swift chipmunk 76](../../web/inputs/galaxy-2397-priyanshugupta28-swift-chipmunk-76.html) | `DesignUI.mount(host, 'galaxy-2397')` | 片段自带 | input、label | 切换选项、聚焦输入、指针悬停 |
| [Smooth skunk 12](../../web/inputs/galaxy-2398-rashadghzi-smooth-skunk-12.html) | `DesignUI.mount(host, 'galaxy-2398')` | [utilities.css](../../web/utilities.css) | label、input | 聚焦输入、指针悬停 |
| [Stupid firefox 88](../../web/inputs/galaxy-2399-rashadghzi-stupid-firefox-88.html) | `DesignUI.mount(host, 'galaxy-2399')` | [utilities.css](../../web/utilities.css) | input、svg | 聚焦输入 |
| [Bitter cobra 27](../../web/inputs/galaxy-2400-rodrypaladin-bitter-cobra-27.html) | `DesignUI.mount(host, 'galaxy-2400')` | 片段自带 | input | 聚焦输入 |
| [Swift chicken 44](../../web/inputs/galaxy-2401-saran2004-swift-chicken-44.html) | `DesignUI.mount(host, 'galaxy-2401')` | 片段自带 | input | 聚焦输入 |
| [Hot panther 0](../../web/inputs/galaxy-2402-sahana-lakshmipathy-hot-panther-0.html) | `DesignUI.mount(host, 'galaxy-2402')` | [utilities.css](../../web/utilities.css) | svg、input | 聚焦输入、指针悬停 |
| [Mean wolverine 8](../../web/inputs/galaxy-2403-santhoshsj-dev-mean-wolverine-8.html) | `DesignUI.mount(host, 'galaxy-2403')` | 片段自带 | input | 聚焦输入 |
| [Ancient sloth 30](../../web/inputs/galaxy-2404-satwinder04-ancient-sloth-30.html) | `DesignUI.mount(host, 'galaxy-2404')` | 片段自带 | input、label | 聚焦输入 |
| [Pink bat 77](../../web/inputs/galaxy-2405-satwinder04-pink-bat-77.html) | `DesignUI.mount(host, 'galaxy-2405')` | 片段自带 | input、label | 聚焦输入 |
| [Ancient goat 9](../../web/inputs/galaxy-2406-selfmadesystem-ancient-goat-9.html) | `DesignUI.mount(host, 'galaxy-2406')` | 片段自带 | input、label、svg、button、a | 切换选项、聚焦输入、指针悬停、按下并释放、点击按钮、观察动画 |
| [Fluffy vampirebat 90](../../web/inputs/galaxy-2407-shoh2008-fluffy-vampirebat-90.html) | `DesignUI.mount(host, 'galaxy-2407')` | 片段自带 | input | 聚焦输入 |
| [Calm shrimp 66](../../web/inputs/galaxy-2408-shubh0408-calm-shrimp-66.html) | `DesignUI.mount(host, 'galaxy-2408')` | [utilities.css](../../web/utilities.css) | input | 聚焦输入 |
| [Brave hound 66](../../web/inputs/galaxy-2409-smit-prajapati-brave-hound-66.html) | `DesignUI.mount(host, 'galaxy-2409')` | 片段自带 | input、svg | 聚焦输入、指针悬停 |
| [Serious goose 17](../../web/inputs/galaxy-2410-smit-prajapati-serious-goose-17.html) | `DesignUI.mount(host, 'galaxy-2410')` | 片段自带 | input、button | 聚焦输入、指针悬停、点击按钮 |
| [Modern rabbit 52](../../web/inputs/galaxy-2411-souravbandyopadhyay-modern-rabbit-52.html) | `DesignUI.mount(host, 'galaxy-2411')` | 片段自带 | input | 聚焦输入、指针悬停 |
| [Cold goose 63](../../web/inputs/galaxy-2412-spacious74-cold-goose-63.html) | `DesignUI.mount(host, 'galaxy-2412')` | 片段自带 | svg、input | 聚焦输入、观察动画 |
| [Black ape 85](../../web/inputs/galaxy-2413-tamaniphiri-black-ape-85.html) | `DesignUI.mount(host, 'galaxy-2413')` | [utilities.css](../../web/utilities.css) | svg、input | 聚焦输入、指针悬停 |
| [Friendly badger 72](../../web/inputs/galaxy-2414-taniadou-friendly-badger-72.html) | `DesignUI.mount(host, 'galaxy-2414')` | 片段自带 | input、label | 聚焦输入 |
| [Fluffy dolphin 33](../../web/inputs/galaxy-2415-techbyelijah-fluffy-dolphin-33.html) | `DesignUI.mount(host, 'galaxy-2415')` | 片段自带 | input | 聚焦输入、指针悬停、观察动画 |
| [Wise treefrog 32](../../web/inputs/galaxy-2416-temrevil-wise-treefrog-32.html) | `DesignUI.mount(host, 'galaxy-2416')` | 片段自带 | input、svg | 聚焦输入、指针悬停、按下并释放 |
| [Orange bat 25](../../web/inputs/galaxy-2417-timtrayler-orange-bat-25.html) | `DesignUI.mount(host, 'galaxy-2417')` | 片段自带 | svg、input | 聚焦输入、指针悬停 |
| [Mean goose 92](../../web/inputs/galaxy-2418-vijinv-mean-goose-92.html) | `DesignUI.mount(host, 'galaxy-2418')` | 片段自带 | input | 聚焦输入 |
| [Bad mole 33](../../web/inputs/galaxy-2419-whitenervosa-bad-mole-33.html) | `DesignUI.mount(host, 'galaxy-2419')` | 片段自带 | input | 聚焦输入、按下并释放 |
| [Average firefox 86](../../web/inputs/galaxy-2420-yaseen549-average-firefox-86.html) | `DesignUI.mount(host, 'galaxy-2420')` | 片段自带 | input | 聚焦输入 |
| [Cowardly emu 68](../../web/inputs/galaxy-2421-yaseen549-cowardly-emu-68.html) | `DesignUI.mount(host, 'galaxy-2421')` | 片段自带 | input | 聚焦输入、按下并释放 |
| [Popular snake 7](../../web/inputs/galaxy-2422-yaseen549-popular-snake-7.html) | `DesignUI.mount(host, 'galaxy-2422')` | 片段自带 | input | 聚焦输入 |
| [Stale frog 25](../../web/inputs/galaxy-2423-yaseen549-stale-frog-25.html) | `DesignUI.mount(host, 'galaxy-2423')` | 片段自带 | input | 聚焦输入 |
| [Brown wolverine 18](../../web/inputs/galaxy-2424-yaya12085-brown-wolverine-18.html) | `DesignUI.mount(host, 'galaxy-2424')` | [utilities.css](../../web/utilities.css) | input、button、svg | 聚焦输入、指针悬停、点击按钮 |
| [Cowardly jellyfish 9](../../web/inputs/galaxy-2425-yaya12085-cowardly-jellyfish-9.html) | `DesignUI.mount(host, 'galaxy-2425')` | [utilities.css](../../web/utilities.css) | label、input | 聚焦输入 |
| [Evil chipmunk 15](../../web/inputs/galaxy-2426-yaya12085-evil-chipmunk-15.html) | `DesignUI.mount(host, 'galaxy-2426')` | 片段自带 | input、button | 聚焦输入、指针悬停、点击按钮 |
| [Hungry goat 59](../../web/inputs/galaxy-2427-yaya12085-hungry-goat-59.html) | `DesignUI.mount(host, 'galaxy-2427')` | [utilities.css](../../web/utilities.css) | label、select、input | 聚焦输入 |
| [New rabbit 37](../../web/inputs/galaxy-2428-yaya12085-new-rabbit-37.html) | `DesignUI.mount(host, 'galaxy-2428')` | 片段自带 | svg、input、button | 聚焦输入、点击按钮、观察动画 |
| [Red parrot 45](../../web/inputs/galaxy-2429-yaya12085-red-parrot-45.html) | `DesignUI.mount(host, 'galaxy-2429')` | 片段自带 | input | 聚焦输入 |
| [Tidy warthog 91](../../web/inputs/galaxy-2430-yaya12085-tidy-warthog-91.html) | `DesignUI.mount(host, 'galaxy-2430')` | 片段自带 | input、svg | 聚焦输入、指针悬停 |
| [Smart turtle 82](../../web/inputs/galaxy-2431-absolutestrange-smart-turtle-82.html) | `DesignUI.mount(host, 'galaxy-2431')` | 片段自带 | input | 聚焦输入、指针悬停 |
| [Hot cat 14](../../web/inputs/galaxy-2432-adamgiebl-hot-cat-14.html) | `DesignUI.mount(host, 'galaxy-2432')` | 片段自带 | input | 聚焦输入 |
| [Ordinary impala 4](../../web/inputs/galaxy-2433-adamgiebl-ordinary-impala-4.html) | `DesignUI.mount(host, 'galaxy-2433')` | 片段自带 | input | 聚焦输入 |
| [Funny treefrog 48](../../web/inputs/galaxy-2434-ahmedyasserdev-funny-treefrog-48.html) | `DesignUI.mount(host, 'galaxy-2434')` | [utilities.css](../../web/utilities.css) | form、button、svg、input | 聚焦输入、点击按钮 |
| [Pretty donkey 11](../../web/inputs/galaxy-2435-ainasoa-pretty-donkey-11.html) | `DesignUI.mount(host, 'galaxy-2435')` | 片段自带 | input | 聚焦输入 |
| [Tender dolphin 38](../../web/inputs/galaxy-2436-akshat-patel28-tender-dolphin-38.html) | `DesignUI.mount(host, 'galaxy-2436')` | 片段自带 | input、svg | 聚焦输入、观察动画 |
| [Evil parrot 25](../../web/inputs/galaxy-2437-alexruix-evil-parrot-25.html) | `DesignUI.mount(host, 'galaxy-2437')` | 片段自带 | input | 聚焦输入、指针悬停 |
| [Evil parrot 59](../../web/inputs/galaxy-2438-alexruix-evil-parrot-59.html) | `DesignUI.mount(host, 'galaxy-2438')` | 片段自带 | input | 聚焦输入、指针悬停 |
| [Fat vampirebat 55](../../web/inputs/galaxy-2439-alexruix-fat-vampirebat-55.html) | `DesignUI.mount(host, 'galaxy-2439')` | 片段自带 | input | 聚焦输入、指针悬停 |
| [Jolly emu 80](../../web/inputs/galaxy-2440-alexruix-jolly-emu-80.html) | `DesignUI.mount(host, 'galaxy-2440')` | 片段自带 | label、input | 聚焦输入、指针悬停 |
| [Plastic shrimp 54](../../web/inputs/galaxy-2441-alexruix-plastic-shrimp-54.html) | `DesignUI.mount(host, 'galaxy-2441')` | 片段自带 | svg、input | 聚焦输入 |
| [Slippery frog 10](../../web/inputs/galaxy-2442-alexruix-slippery-frog-10.html) | `DesignUI.mount(host, 'galaxy-2442')` | 片段自带 | svg、input | 聚焦输入、指针悬停 |
| [Slippery snail 18](../../web/inputs/galaxy-2443-alexruix-slippery-snail-18.html) | `DesignUI.mount(host, 'galaxy-2443')` | 片段自带 | input、label | 聚焦输入 |
| [Green deer 16](../../web/inputs/galaxy-2444-andrew-demchenk0-green-deer-16.html) | `DesignUI.mount(host, 'galaxy-2444')` | 片段自带 | label、input | 聚焦输入 |
| [Polite stingray 67](../../web/inputs/galaxy-2445-andrew-demchenk0-polite-stingray-67.html) | `DesignUI.mount(host, 'galaxy-2445')` | 片段自带 | input | 聚焦输入 |
| [Nasty impala 89](../../web/inputs/galaxy-2446-anniekoop-nasty-impala-89.html) | `DesignUI.mount(host, 'galaxy-2446')` | 片段自带 | input | 聚焦输入 |
| [Plastic parrot 88](../../web/inputs/galaxy-2447-ayman-ashine-plastic-parrot-88.html) | `DesignUI.mount(host, 'galaxy-2447')` | [utilities.css](../../web/utilities.css) | input | 聚焦输入 |
| [Gentle pig 32](../../web/inputs/galaxy-2448-barisdogansutcu-gentle-pig-32.html) | `DesignUI.mount(host, 'galaxy-2448')` | 片段自带 | input | 聚焦输入 |
| [Stale fly 98](../../web/inputs/galaxy-2449-bedirhan-arslan-stale-fly-98.html) | `DesignUI.mount(host, 'galaxy-2449')` | 片段自带 | form、input | 聚焦输入、指针悬停 |
| [Lucky baboon 4](../../web/inputs/galaxy-2450-benjimich-lucky-baboon-4.html) | `DesignUI.mount(host, 'galaxy-2450')` | 片段自带 | input、button、svg | 聚焦输入、指针悬停、点击按钮 |
| [Hard pig 16](../../web/inputs/galaxy-2451-boryanakrasteva-hard-pig-16.html) | `DesignUI.mount(host, 'galaxy-2451')` | 片段自带 | input、svg | 聚焦输入、指针悬停、观察动画 |
| [Perfect lizard 67](../../web/inputs/galaxy-2452-boryanakrasteva-perfect-lizard-67.html) | `DesignUI.mount(host, 'galaxy-2452')` | 片段自带 | button、svg、input | 聚焦输入、点击按钮 |
| [Wet quail 86](../../web/inputs/galaxy-2453-catraco-wet-quail-86.html) | `DesignUI.mount(host, 'galaxy-2453')` | 片段自带 | input | 聚焦输入、指针悬停 |
| [Tasty gecko 98](../../web/inputs/galaxy-2454-chethan025-tasty-gecko-98.html) | `DesignUI.mount(host, 'galaxy-2454')` | 片段自带 | input | 聚焦输入、指针悬停 |
| [Proud husky 84](../../web/inputs/galaxy-2455-cohencoo-proud-husky-84.html) | `DesignUI.mount(host, 'galaxy-2455')` | 片段自带 | input | 聚焦输入 |
| [Tiny robin 35](../../web/inputs/galaxy-2456-danilppzz-tiny-robin-35.html) | `DesignUI.mount(host, 'galaxy-2456')` | 片段自带 | input | 聚焦输入、指针悬停 |
| [Neat impala 82](../../web/inputs/galaxy-2457-deepak16375-neat-impala-82.html) | `DesignUI.mount(host, 'galaxy-2457')` | 片段自带 | input、button | 聚焦输入、点击按钮 |
| [Stupid jellyfish 26](../../web/inputs/galaxy-2458-denswastaken-stupid-jellyfish-26.html) | `DesignUI.mount(host, 'galaxy-2458')` | 片段自带 | input、button | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Fuzzy panda 69](../../web/inputs/galaxy-2459-devestter-fuzzy-panda-69.html) | `DesignUI.mount(host, 'galaxy-2459')` | 片段自带 | form、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Smart lionfish 91](../../web/inputs/galaxy-2460-devkatyall-smart-lionfish-91.html) | `DesignUI.mount(host, 'galaxy-2460')` | 片段自带 | input、button | 聚焦输入、按下并释放、点击按钮、观察动画 |
| [Bright goat 87](../../web/inputs/galaxy-2461-doniaskima-bright-goat-87.html) | `DesignUI.mount(host, 'galaxy-2461')` | 片段自带 | input、label | 聚焦输入 |
| [Nice otter 15](../../web/inputs/galaxy-2462-elijahgummer-nice-otter-15.html) | `DesignUI.mount(host, 'galaxy-2462')` | 片段自带 | input | 聚焦输入、指针悬停 |
| [Short baboon 22](../../web/inputs/galaxy-2463-elijahgummer-short-baboon-22.html) | `DesignUI.mount(host, 'galaxy-2463')` | 片段自带 | input、label | 聚焦输入 |
| [Plastic rattlesnake 49](../../web/inputs/galaxy-2464-emmanuelh-dev-plastic-rattlesnake-49.html) | `DesignUI.mount(host, 'galaxy-2464')` | [utilities.css](../../web/utilities.css) | svg、input | 聚焦输入、指针悬停 |
| [Rotten eagle 16](../../web/inputs/galaxy-2465-emmanuelh-dev-rotten-eagle-16.html) | `DesignUI.mount(host, 'galaxy-2465')` | [utilities.css](../../web/utilities.css) | input | 聚焦输入 |
| [Dangerous cat 78](../../web/inputs/galaxy-2466-ercnersoy-dangerous-cat-78.html) | `DesignUI.mount(host, 'galaxy-2466')` | 片段自带 | input | 聚焦输入 |
| [Good insect 28](../../web/inputs/galaxy-2467-escannord-good-insect-28.html) | `DesignUI.mount(host, 'galaxy-2467')` | 片段自带 | label、svg、input | 聚焦输入 |
| [Hot yak 44](../../web/inputs/galaxy-2468-escannord-hot-yak-44.html) | `DesignUI.mount(host, 'galaxy-2468')` | 片段自带 | svg、input | 聚焦输入 |
| [Weak wombat 42](../../web/inputs/galaxy-2469-escannord-weak-wombat-42.html) | `DesignUI.mount(host, 'galaxy-2469')` | 片段自带 | input | 聚焦输入 |
| [Strange goose 48](../../web/inputs/galaxy-2470-eslam-hany-strange-goose-48.html) | `DesignUI.mount(host, 'galaxy-2470')` | 片段自带 | input、label | 聚焦输入 |
| [Fat pig 29](../../web/inputs/galaxy-2471-fanishah-fat-pig-29.html) | `DesignUI.mount(host, 'galaxy-2471')` | 片段自带 | form、input、button | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Honest bat 69](../../web/inputs/galaxy-2472-fbernack-honest-bat-69.html) | `DesignUI.mount(host, 'galaxy-2472')` | 片段自带 | label、input | 聚焦输入、指针悬停 |
| [Hot rabbit 16](../../web/inputs/galaxy-2473-gaeliam100-hot-rabbit-16.html) | `DesignUI.mount(host, 'galaxy-2473')` | [utilities.css](../../web/utilities.css) | input、label | 聚焦输入 |
| [Bitter donkey 79](../../web/inputs/galaxy-2474-garerim-bitter-donkey-79.html) | `DesignUI.mount(host, 'galaxy-2474')` | 片段自带 | input | 聚焦输入 |
| [Rare moth 56](../../web/inputs/galaxy-2475-garerim-rare-moth-56.html) | `DesignUI.mount(host, 'galaxy-2475')` | 片段自带 | input、svg | 聚焦输入 |
| [Hot termite 89](../../web/inputs/galaxy-2476-guilhermeyohan-hot-termite-89.html) | `DesignUI.mount(host, 'galaxy-2476')` | 片段自带 | input、label | 聚焦输入、指针悬停 |
| [Cowardly jellyfish 52](../../web/inputs/galaxy-2477-jamaldine-hub-cowardly-jellyfish-52.html) | `DesignUI.mount(host, 'galaxy-2477')` | 片段自带 | input | 聚焦输入 |
| [Shaggy cheetah 22](../../web/inputs/galaxy-2478-jamik-dev-shaggy-cheetah-22.html) | `DesignUI.mount(host, 'galaxy-2478')` | [utilities.css](../../web/utilities.css) | input、svg | 聚焦输入、指针悬停 |
| [Unlucky panda 29](../../web/inputs/galaxy-2479-jamik-dev-unlucky-panda-29.html) | `DesignUI.mount(host, 'galaxy-2479')` | [utilities.css](../../web/utilities.css) | form、label、svg、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Breezy fireant 74](../../web/inputs/galaxy-2480-javierbarroso-breezy-fireant-74.html) | `DesignUI.mount(host, 'galaxy-2480')` | 片段自带 | input、svg | 聚焦输入 |
| [Shy snake 4](../../web/inputs/galaxy-2481-joe-watson-sbf-shy-snake-4.html) | `DesignUI.mount(host, 'galaxy-2481')` | 片段自带 | input、button、svg | 聚焦输入、指针悬停、点击按钮 |
| [Cowardly sloth 72](../../web/inputs/galaxy-2482-jubayer-10-cowardly-sloth-72.html) | `DesignUI.mount(host, 'galaxy-2482')` | [utilities.css](../../web/utilities.css) | input、svg | 聚焦输入 |
| [Pretty wolverine 81](../../web/inputs/galaxy-2483-jubayer-10-pretty-wolverine-81.html) | `DesignUI.mount(host, 'galaxy-2483')` | [utilities.css](../../web/utilities.css) | svg、input | 聚焦输入、指针悬停 |
| [Selfish fly 10](../../web/inputs/galaxy-2484-jubayer-10-selfish-fly-10.html) | `DesignUI.mount(host, 'galaxy-2484')` | [utilities.css](../../web/utilities.css) | label、input、svg | 聚焦输入 |
| [Sharp otter 56](../../web/inputs/galaxy-2485-jubayer-10-sharp-otter-56.html) | `DesignUI.mount(host, 'galaxy-2485')` | [utilities.css](../../web/utilities.css) | form、input、label | 聚焦输入 |
| [Lovely fly 87](../../web/inputs/galaxy-2486-kamehame-ha-lovely-fly-87.html) | `DesignUI.mount(host, 'galaxy-2486')` | 片段自带 | label、input | 聚焦输入 |
| [Purple bullfrog 33](../../web/inputs/galaxy-2487-kamehame-ha-purple-bullfrog-33.html) | `DesignUI.mount(host, 'galaxy-2487')` | [utilities.css](../../web/utilities.css) | label、input | 聚焦输入 |
| [Silent dodo 36](../../web/inputs/galaxy-2488-kamehame-ha-silent-dodo-36.html) | `DesignUI.mount(host, 'galaxy-2488')` | 片段自带 | input | 聚焦输入 |
| [Splendid starfish 73](../../web/inputs/galaxy-2489-krlozcj-splendid-starfish-73.html) | `DesignUI.mount(host, 'galaxy-2489')` | 片段自带 | input、svg | 聚焦输入 |
| [Helpless bulldog 88](../../web/inputs/galaxy-2490-laminelawal-helpless-bulldog-88.html) | `DesignUI.mount(host, 'galaxy-2490')` | 片段自带 | input | 聚焦输入 |
| [Helpless swan 97](../../web/inputs/galaxy-2491-lenfear23-helpless-swan-97.html) | `DesignUI.mount(host, 'galaxy-2491')` | 片段自带 | input | 聚焦输入 |
| [Warm eel 62](../../web/inputs/galaxy-2492-liyaxu123-warm-eel-62.html) | `DesignUI.mount(host, 'galaxy-2492')` | 片段自带 | input、label | 聚焦输入 |
| [White wombat 51](../../web/inputs/galaxy-2493-mrcool7-white-wombat-51.html) | `DesignUI.mount(host, 'galaxy-2493')` | 片段自带 | input | 聚焦输入、指针悬停、观察动画 |
| [Grumpy eel 20](../../web/inputs/galaxy-2494-marcelodolza-grumpy-eel-20.html) | `DesignUI.mount(host, 'galaxy-2494')` | 片段自带 | input、svg、button、label、a | 切换选项、聚焦输入、指针悬停、点击按钮、观察动画 |
| [Hot dragonfly 100](../../web/inputs/galaxy-2495-marcos700x-hot-dragonfly-100.html) | `DesignUI.mount(host, 'galaxy-2495')` | 片段自带 | input | 聚焦输入、观察动画 |
| [Wet bobcat 17](../../web/inputs/galaxy-2496-mowalee-wet-bobcat-17.html) | `DesignUI.mount(host, 'galaxy-2496')` | [utilities.css](../../web/utilities.css) | input、label、svg | 聚焦输入 |
| [Fluffy bird 66](../../web/inputs/galaxy-2497-mrhyddenn-fluffy-bird-66.html) | `DesignUI.mount(host, 'galaxy-2497')` | 片段自带 | input、label | 聚焦输入 |
| [Angry dolphin 56](../../web/inputs/galaxy-2498-naelawadallah-angry-dolphin-56.html) | `DesignUI.mount(host, 'galaxy-2498')` | 片段自带 | input、button、svg | 聚焦输入、指针悬停、点击按钮 |
| [Dangerous newt 42](../../web/inputs/galaxy-2499-omar49511-dangerous-newt-42.html) | `DesignUI.mount(host, 'galaxy-2499')` | 片段自带 | button、svg、input | 聚焦输入、指针悬停、点击按钮 |
| [Good parrot 26](../../web/inputs/galaxy-2500-omriluz-good-parrot-26.html) | `DesignUI.mount(host, 'galaxy-2500')` | [utilities.css](../../web/utilities.css) | input、button、svg | 聚焦输入、点击按钮 |
| [Big sloth 59](../../web/inputs/galaxy-2501-ozgeozkaraa01-big-sloth-59.html) | `DesignUI.mount(host, 'galaxy-2501')` | 片段自带 | input | 聚焦输入 |
| [Sharp rattlesnake 74](../../web/inputs/galaxy-2502-ozgeozkaraa01-sharp-rattlesnake-74.html) | `DesignUI.mount(host, 'galaxy-2502')` | 片段自带 | svg、input | 聚焦输入、指针悬停 |
| [Yellow fox 100](../../web/inputs/galaxy-2503-pablofernz-yellow-fox-100.html) | `DesignUI.mount(host, 'galaxy-2503')` | 片段自带 | input、label | 聚焦输入 |
| [Stale bobcat 33](../../web/inputs/galaxy-2504-roroland-stale-bobcat-33.html) | `DesignUI.mount(host, 'galaxy-2504')` | 片段自带 | label、input | 聚焦输入 |
| [Moody cow 18](../../web/inputs/galaxy-2505-rricol-moody-cow-18.html) | `DesignUI.mount(host, 'galaxy-2505')` | 片段自带 | label、input | 聚焦输入 |
| [Gentle yak 43](../../web/inputs/galaxy-2506-sabbircoder07-gentle-yak-43.html) | `DesignUI.mount(host, 'galaxy-2506')` | 片段自带 | form、button、svg、input | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Tough cat 68](../../web/inputs/galaxy-2507-sabbircoder07-tough-cat-68.html) | `DesignUI.mount(host, 'galaxy-2507')` | 片段自带 | input | 聚焦输入 |
| [Gentle dragon 92](../../web/inputs/galaxy-2508-saidbl1-gentle-dragon-92.html) | `DesignUI.mount(host, 'galaxy-2508')` | 片段自带 | input | 聚焦输入 |
| [Little eagle 84](../../web/inputs/galaxy-2509-saidbl1-little-eagle-84.html) | `DesignUI.mount(host, 'galaxy-2509')` | 片段自带 | input | 聚焦输入 |
| [Polite dingo 63](../../web/inputs/galaxy-2510-saidbl1-polite-dingo-63.html) | `DesignUI.mount(host, 'galaxy-2510')` | 片段自带 | input | 聚焦输入 |
| [Sharp hound 14](../../web/inputs/galaxy-2511-satisshtechie-sharp-hound-14.html) | `DesignUI.mount(host, 'galaxy-2511')` | 片段自带 | input | 聚焦输入、指针悬停 |
| [Fast dodo 69](../../web/inputs/galaxy-2512-satyamchaudharydev-fast-dodo-69.html) | `DesignUI.mount(host, 'galaxy-2512')` | 片段自带 | input | 聚焦输入、指针悬停 |
| [Plastic bobcat 37](../../web/inputs/galaxy-2513-satyamchaudharydev-plastic-bobcat-37.html) | `DesignUI.mount(host, 'galaxy-2513')` | 片段自带 | form、button、svg、input | 聚焦输入、点击按钮 |
| [Slippery parrot 22](../../web/inputs/galaxy-2514-satyamchaudharydev-slippery-parrot-22.html) | `DesignUI.mount(host, 'galaxy-2514')` | 片段自带 | form、label、input、svg、button | 聚焦输入、点击按钮 |
| [Tasty dingo 5](../../web/inputs/galaxy-2515-satyamchaudharydev-tasty-dingo-5.html) | `DesignUI.mount(host, 'galaxy-2515')` | 片段自带 | form、label、input、svg、button | 聚焦输入、指针悬停、按下并释放、点击按钮 |
| [Average elephant 52](../../web/inputs/galaxy-2516-seyed-mohsen-mousavi-average-elephant-52.html) | `DesignUI.mount(host, 'galaxy-2516')` | 片段自带 | svg、input | 聚焦输入 |
| [Blue impala 67](../../web/inputs/galaxy-2517-seyed-mohsen-mousavi-blue-impala-67.html) | `DesignUI.mount(host, 'galaxy-2517')` | [utilities.css](../../web/utilities.css) | input、svg | 聚焦输入 |
| [Chatty frog 63](../../web/inputs/galaxy-2518-seyed-mohsen-mousavi-chatty-frog-63.html) | `DesignUI.mount(host, 'galaxy-2518')` | 片段自带 | label、input、svg | 聚焦输入 |
| [Hard warthog 73](../../web/inputs/galaxy-2519-shadowmurphy-hard-warthog-73.html) | `DesignUI.mount(host, 'galaxy-2519')` | 片段自带 | input | 聚焦输入、指针悬停 |
| [Selfish bulldog 79](../../web/inputs/galaxy-2520-shadowmurphy-selfish-bulldog-79.html) | `DesignUI.mount(host, 'galaxy-2520')` | 片段自带 | input | 聚焦输入、指针悬停、按下并释放 |
| [Serious moose 70](../../web/inputs/galaxy-2521-siraj-ha-serious-moose-70.html) | `DesignUI.mount(host, 'galaxy-2521')` | 片段自带 | form、svg、input | 聚焦输入、指针悬停、观察动画 |
| [Lovely bulldog 50](../../web/inputs/galaxy-2522-sonusng-lovely-bulldog-50.html) | `DesignUI.mount(host, 'galaxy-2522')` | 片段自带 | input | 聚焦输入、观察动画 |
| [Calm eel 15](../../web/inputs/galaxy-2523-themrsami-calm-eel-15.html) | `DesignUI.mount(host, 'galaxy-2523')` | 片段自带 | input、svg | 聚焦输入、指针悬停 |
| [Fat parrot 54](../../web/inputs/galaxy-2524-tiagoadag1203-fat-parrot-54.html) | `DesignUI.mount(host, 'galaxy-2524')` | 片段自带 | input | 聚焦输入、观察动画 |
| [Yellow stingray 17](../../web/inputs/galaxy-2525-vikas7754-yellow-stingray-17.html) | `DesignUI.mount(host, 'galaxy-2525')` | 片段自带 | svg、input、a | 聚焦输入、观察动画 |
| [Selfish octopus 83](../../web/inputs/galaxy-2526-vikramsinghnegi-selfish-octopus-83.html) | `DesignUI.mount(host, 'galaxy-2526')` | 片段自带 | input | 聚焦输入 |
| [Cuddly deer 66](../../web/inputs/galaxy-2527-vinodjangid07-cuddly-deer-66.html) | `DesignUI.mount(host, 'galaxy-2527')` | 片段自带 | label、input | 聚焦输入 |
| [Good donkey 28](../../web/inputs/galaxy-2528-vinodjangid07-good-donkey-28.html) | `DesignUI.mount(host, 'galaxy-2528')` | 片段自带 | label、svg、input、button | 聚焦输入、指针悬停、点击按钮 |
| [Good grasshopper 52](../../web/inputs/galaxy-2529-vinodjangid07-good-grasshopper-52.html) | `DesignUI.mount(host, 'galaxy-2529')` | 片段自带 | input、label、svg、button | 聚焦输入、指针悬停、点击按钮 |
| [Hot warthog 7](../../web/inputs/galaxy-2530-vinodjangid07-hot-warthog-7.html) | `DesignUI.mount(host, 'galaxy-2530')` | 片段自带 | input、label、svg | 聚焦输入 |
| [Modern tiger 48](../../web/inputs/galaxy-2531-vinodjangid07-modern-tiger-48.html) | `DesignUI.mount(host, 'galaxy-2531')` | 片段自带 | input | 聚焦输入 |
| [Weak fish 12](../../web/inputs/galaxy-2532-vinodjangid07-weak-fish-12.html) | `DesignUI.mount(host, 'galaxy-2532')` | 片段自带 | input、svg | 聚焦输入 |
| [Moody swan 60](../../web/inputs/galaxy-2533-vnuny-moody-swan-60.html) | `DesignUI.mount(host, 'galaxy-2533')` | 片段自带 | input、svg | 切换选项、聚焦输入 |
| [Quick fireant 96](../../web/inputs/galaxy-2534-xetrov47-quick-fireant-96.html) | `DesignUI.mount(host, 'galaxy-2534')` | 片段自带 | input、button、svg | 聚焦输入、指针悬停、点击按钮 |
