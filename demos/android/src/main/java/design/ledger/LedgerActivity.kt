package design.ledger

import android.content.Context
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.BackHandler
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.*
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.runtime.*
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.*
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import design.ui.DesignButton
import design.ui.DesignTheme
import org.json.JSONArray
import org.json.JSONObject
import top.yukonga.miuix.kmp.basic.Text
import top.yukonga.miuix.kmp.window.WindowBottomSheet
import java.time.LocalDate
import java.time.YearMonth
import java.time.format.DateTimeFormatter
import java.util.Locale
import java.util.UUID
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext

private val categories = listOf("餐饮", "交通", "购物", "生活", "工资", "其他")
private val accents = listOf(0xFFFEE4C5, 0xFFD7E8FF, 0xFFE9DEFC, 0xFFFADDE5, 0xFFD8F3DC, 0xFFE3E4F5)
private val green = Color(0xFF085C4A)
private val ink = Color(0xFF172C28)
private val muted = Color(0xFF526460)
private val paper = Color(0xFFF4F6F0)
private val surface = RoundedCornerShape(26.dp)

private data class Entry(val id: String, val date: LocalDate, val category: Int, val cents: Long, val memo: String)
private fun money(value: Long): String = String.format(Locale.US, "%s%d.%02d",
    if (value < 0) "−" else "", kotlin.math.abs(value / 100), kotlin.math.abs(value % 100))

private fun amount(text: String): Long? {
    val value = text.replace(',', '.')
    if (!Regex("[0-9]{1,9}([.][0-9]{1,2})?").matches(value)) return null
    val fen = value.substringBefore('.').toLong() * 100 + value.substringAfter('.', "").padEnd(2, '0').toLong()
    return fen.takeIf { it > 0 }
}

private class Book(context: Context) {
    private val preferences = context.getSharedPreferences("ledger", Context.MODE_PRIVATE)
    fun load(): List<Entry> {
        val data = JSONArray(preferences.getString("rows", "[]")!!)
        return List(data.length()) {
            val row = data.getJSONObject(it)
            Entry(row.getString("id"), LocalDate.parse(row.getString("date")),
                row.getInt("category").also { key -> require(key in categories.indices) },
                row.getLong("cents"), row.getString("memo"))
        }
    }

    fun store(rows: List<Entry>): Boolean {
        val data = JSONArray()
        for (row in rows) data.put(JSONObject().put("id", row.id).put("date", row.date.toString())
            .put("category", row.category).put("cents", row.cents).put("memo", row.memo))
        return preferences.edit().putString("rows", data.toString()).commit()
    }
}

class LedgerActivity : ComponentActivity() {
    override fun onCreate(state: Bundle?) {
        super.onCreate(state)
        enableEdgeToEdge()
        setContent { DesignTheme { Ledger() } }
    }
}

@Composable
private fun Ledger() {
    val context = LocalContext.current
    val book = remember { Book(context.applicationContext) }
    var entries by remember { mutableStateOf<List<Entry>?>(null) }
    var error by remember { mutableStateOf("") }
    var busy by remember { mutableStateOf(false) }
    var monthKey by rememberSaveable { mutableStateOf(YearMonth.now().toString()) }
    val month = YearMonth.parse(monthKey)
    var adding by rememberSaveable { mutableStateOf(false) }
    var selected by rememberSaveable { mutableStateOf<String?>(null) }
    var confirming by rememberSaveable { mutableStateOf(false) }
    val scope = rememberCoroutineScope()
    val rows = entries.orEmpty().filter { YearMonth.from(it.date) == month }
    val current = rows.find { it.id == selected }

    LaunchedEffect(book) {
        entries = withContext(Dispatchers.IO) { runCatching { book.load() }.getOrNull() }
        if (entries == null) error = "账本读取失败，已停止写入"
    }
    fun close() {
        if (busy) return
        adding = false
        selected = null
        confirming = false
        if (entries != null) error = ""
    }
    fun persist(next: List<Entry>) {
        if (busy || entries == null) return
        busy = true
        scope.launch {
            val written = withContext(Dispatchers.IO) { runCatching { book.store(next) }.getOrDefault(false) }
            busy = false
            if (written) {
                entries = next
                close()
            } else error = "保存失败，请重试"
        }
    }

    Column(Modifier.fillMaxSize().background(paper).safeDrawingPadding().padding(horizontal = 20.dp)) {
        Row(Modifier.fillMaxWidth().heightIn(min = 64.dp), Arrangement.SpaceBetween, Alignment.CenterVertically) {
            Text("小账", fontSize = 24.sp, color = ink, fontWeight = FontWeight.Bold)
            Row(verticalAlignment = Alignment.CenterVertically) {
                Action("‹", "上个月") { monthKey = month.minusMonths(1).toString() }
                Text(month.format(DateTimeFormatter.ofPattern("yyyy 年 M 月")), color = ink, fontSize = 15.sp)
                Action("›", "下个月") { monthKey = month.plusMonths(1).toString() }
            }
        }
        key(monthKey) {
            LazyColumn(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(12.dp)) {
                item { Summary(rows) }
                item { Text("收支明细", color = ink, fontWeight = FontWeight.Bold, fontSize = 21.sp,
                    modifier = Modifier.padding(top = 10.dp)) }
                if (entries == null || rows.isEmpty()) item {
                    Column(Modifier.fillMaxWidth().padding(vertical = 44.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                        Text(when {
                            error.isNotEmpty() -> error
                            entries == null -> "正在读取账本"
                            else -> "本月还没有记录"
                        }, fontSize = 18.sp, color = ink)
                        if (entries != null) Text("点下方的记一笔，添加第一条收支。", color = muted,
                            modifier = Modifier.padding(top = 8.dp))
                    }
                }
                items(rows, key = { it.id }) { row ->
                    Row(Modifier.fillMaxWidth().animateItem().clip(RoundedCornerShape(18.dp))
                        .background(Color.White).clickable { selected = row.id }.padding(15.dp),
                        verticalAlignment = Alignment.CenterVertically) {
                        Box(Modifier.clip(RoundedCornerShape(14.dp)).background(Color(accents[row.category]))
                            .size(46.dp), contentAlignment = Alignment.Center) {
                            Text(categories[row.category].take(1), color = ink, fontWeight = FontWeight.Bold, fontSize = 18.sp)
                        }
                        Column(Modifier.weight(1f).padding(horizontal = 12.dp)) {
                            Text(row.memo.ifBlank { categories[row.category] }, color = ink, fontSize = 17.sp, fontWeight = FontWeight.SemiBold)
                            Text(row.date.format(DateTimeFormatter.ofPattern("M月d日")) + " · " + categories[row.category],
                                fontSize = 12.sp, color = muted)
                        }
                        Text((if (row.cents > 0) "+" else "") + money(row.cents),
                            fontSize = 17.sp, fontWeight = FontWeight.Bold, color = if (row.cents > 0) green else ink,
                            modifier = Modifier.widthIn(max = 148.dp))
                    }
                }
            }
        }
        DesignButton(onClick = { adding = true }, modifier = Modifier.fillMaxWidth().padding(vertical = 14.dp).heightIn(min = 56.dp),
            enabled = entries != null && !busy) { Text("＋ 记一笔", color = Color.White, fontSize = 18.sp) }
    }
    if (adding) {
        WindowBottomSheet(show = true, title = "记一笔", onDismissRequest = ::close) {
            EntryForm(busy, error, ::close) { cents, group, memo ->
                val today = LocalDate.now()
                val date = if (YearMonth.from(today) == month) today else month.atDay(1)
                persist(listOf(Entry(UUID.randomUUID().toString(), date, group, cents, memo)) + entries.orEmpty())
            }
        }
    }
    if (current != null) {
        WindowBottomSheet(show = true, title = "账单详情", onDismissRequest = ::close) {
            Column(Modifier.verticalScroll(rememberScrollState()).padding(20.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
                Text("¥ " + money(current.cents), fontSize = 31.sp, color = ink)
                Text(categories[current.category] + " · " + current.date, color = muted)
                Text(current.memo.ifBlank { "无备注" }, color = ink)
                if (error.isNotEmpty()) Text(error, color = Color(0xFFA92D27))
                if (confirming) Text("确认删除这笔记录？", color = ink)
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                    Action(if (confirming) "取消" else "关闭") { if (confirming) confirming = false else close() }
                    Action(if (confirming) "确认删除" else "删除记录", danger = true) {
                        if (confirming) persist(entries.orEmpty().filterNot { it.id == current.id })
                        else confirming = true
                    }
                }
            }
            BackHandler(enabled = confirming) { confirming = false }
        }
    }
}

@Composable
private fun Action(label: String, description: String = label, danger: Boolean = false, click: () -> Unit) {
    Box(Modifier.defaultMinSize(48.dp, 48.dp).clip(surface).clickable(onClick = click)
        .clearAndSetSemantics {
            contentDescription = description
            onClick { click(); true }
        }, contentAlignment = Alignment.Center) {
        Text(label, fontSize = if (label.length == 1) 28.sp else 17.sp,
            color = if (danger) Color(0xFFAD3228) else green)
    }
}

@Composable
private fun Summary(rows: List<Entry>) {
    val income = rows.sumOf { maxOf(0L, it.cents) }
    val spent = rows.sumOf { -minOf(0L, it.cents) }
    Column(Modifier.fillMaxWidth().clip(surface).background(green).padding(22.dp),
        verticalArrangement = Arrangement.spacedBy(11.dp)) {
        Text("本月结余  ·  CNY", color = Color.White, fontSize = 15.sp)
        Text("¥ " + money(income - spent), color = Color.White, fontSize = 36.sp, fontWeight = FontWeight.SemiBold)
        Row(Modifier.fillMaxWidth(), Arrangement.SpaceBetween) {
            Text("收入  " + money(income), color = Color.White, modifier = Modifier.weight(1f))
            Text("支出  " + money(spent), color = Color.White, modifier = Modifier.weight(1f))
        }
        if (spent == 0L) Text("本月暂无支出", color = Color.White)
        else for (i in categories.indices) {
            val part = rows.filter { it.category == i && it.cents < 0 }.sumOf { -it.cents }
            if (part > 0) {
                val share = part.toFloat() / spent
                Column(verticalArrangement = Arrangement.spacedBy(5.dp)) {
                    Text(categories[i] + "   " + money(part) + String.format(Locale.CHINA, "  ·  %.1f%%", share * 100),
                        color = Color.White, fontSize = 13.sp)
                    Box(Modifier.fillMaxWidth().height(5.dp).clip(surface).background(Color.White.copy(.22f))) {
                        Box(Modifier.fillMaxHeight().fillMaxWidth(share).background(Color(0xFF98F5C9)))
                    }
                }
            }
        }
    }
}

@Composable
private fun EntryForm(busy: Boolean, problem: String, cancel: () -> Unit, submit: (Long, Int, String) -> Unit) {
    var income by rememberSaveable { mutableStateOf(false) }
    var category by rememberSaveable { mutableIntStateOf(0) }
    var input by rememberSaveable { mutableStateOf("") }
    var memo by rememberSaveable { mutableStateOf("") }
    var invalid by rememberSaveable { mutableStateOf(false) }
    val cents = amount(input)
    Column(Modifier.fillMaxWidth().imePadding().verticalScroll(rememberScrollState()).padding(horizontal = 18.dp),
        verticalArrangement = Arrangement.spacedBy(14.dp)) {
        Row(Modifier.fillMaxWidth(), Arrangement.SpaceBetween, Alignment.CenterVertically) {
            Action("取消", click = cancel)
            Choice("支出", !income) { income = false; category = 0 }
            Choice("收入", income) { income = true; category = 4 }
        }
        Field("金额（元）", input, true) { input = it; invalid = false }
        if (invalid) Text("请输入正金额，整数最多九位，小数最多两位", color = Color(0xFFAD3228))
        for (line in categories.indices.chunked(3)) {
            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(7.dp)) {
                for (i in line) {
                    Choice(categories[i], category == i, Modifier.weight(1f)) { category = i }
                }
            }
        }
        Field("备注（选填）", memo, false) { memo = it }
        if (problem.isNotEmpty()) Text(problem, color = Color(0xFFAD3228))
        DesignButton(onClick = {
            if (cents == null) invalid = true else submit(if (income) cents else -cents, category, memo)
        }, enabled = !busy, modifier = Modifier.fillMaxWidth().padding(bottom = 18.dp).heightIn(min = 54.dp)) {
            Text(if (busy) "正在保存" else "保存", color = Color.White, fontSize = 17.sp)
        }
    }
}

@Composable
private fun Choice(label: String, active: Boolean, modifier: Modifier = Modifier, click: () -> Unit) {
    Box(modifier.clip(surface).background(if (active) green else paper).clickable(onClick = click)
        .semantics { selected = active }.heightIn(min = 48.dp).padding(horizontal = 17.dp),
        contentAlignment = Alignment.Center) {
        Text(label, color = if (active) Color.White else ink)
    }
}

@Composable
private fun Field(label: String, value: String, amount: Boolean, update: (String) -> Unit) {
    Column {
        Text(label, color = muted, fontSize = 14.sp, modifier = Modifier.clearAndSetSemantics {})
        BasicTextField(value, update, Modifier.fillMaxWidth().padding(top = 5.dp).clip(RoundedCornerShape(16.dp))
            .background(paper).semantics { contentDescription = label }.padding(14.dp),
            singleLine = true, textStyle = TextStyle(color = ink, fontSize = if (amount) 30.sp else 18.sp),
            keyboardOptions = KeyboardOptions(keyboardType = if (amount) KeyboardType.Decimal else KeyboardType.Text))
    }
}
