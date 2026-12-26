# GlassTextField

`GlassTextField` 是适配 GlassDialog 与 GlassBottomSheet 等半透明玻璃表面的文本输入框。它基于 TextField 并默认使用 `GlassTextFieldDefaults.textFieldColors()`，以在磨砂玻璃背景上保持清晰的容器边界与占位标签对比度。

## 引入

```kotlin
import androidx.compose.foundation.text.input.rememberTextFieldState
import top.yukonga.miuix.kmp.glass.GlassTextField
```

## 基本用法

```kotlin
val textState = rememberTextFieldState()

GlassTextField(
    state = textState,
    label = "请输入内容…",
    useLabelAsPlaceholder = true,
)
```

## 属性

`GlassTextField` 接收与 TextField 相同的参数，其中 `colors` 默认为 `GlassTextFieldDefaults.textFieldColors()`，`cornerRadius` 默认为 `GlassTextFieldDefaults.CornerRadius`，`insideMargin` 默认为 `GlassTextFieldDefaults.InsideMargin`。

## 默认值

### GlassTextFieldDefaults

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| CornerRadius | Dp | 默认圆角（`TextFieldDefaults.CornerRadius`） |
| InsideMargin | DpSize | 默认内边距（`TextFieldDefaults.InsideMargin`） |
| textFieldColors(...) | TextFieldColors | 适配玻璃表面的半透明填充色与高对比度标签色 |
