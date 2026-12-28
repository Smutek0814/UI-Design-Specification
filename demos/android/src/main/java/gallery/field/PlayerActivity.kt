package gallery.field

import android.graphics.BitmapFactory
import android.media.AudioAttributes
import android.media.MediaPlayer
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.SystemBarStyle
import androidx.compose.foundation.*
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.ui.layout.ContentScale
import top.yukonga.miuix.kmp.icon.MiuixIcons
import top.yukonga.miuix.kmp.icon.symbol.*
import top.yukonga.miuix.kmp.symbol.Symbol
import top.yukonga.miuix.kmp.symbol.VariableSymbol
import top.yukonga.miuix.kmp.window.WindowBottomSheet
import androidx.compose.runtime.*
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip

import androidx.compose.ui.graphics.*

import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.*
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import design.ui.DesignTheme
import kotlinx.coroutines.delay
import top.yukonga.miuix.kmp.basic.IconButton
import top.yukonga.miuix.kmp.basic.Text
import top.yukonga.miuix.kmp.basic.SliderDefaults
import top.yukonga.miuix.kmp.basic.Slider

class PlayerActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge(statusBarStyle = SystemBarStyle.dark(android.graphics.Color.TRANSPARENT))
        setContent { DesignTheme(dark = true) { Player() } }
    }
}

private data class Track(val title: String, val genre: String, val tint: Color)
private val tracks = listOf(
    Track("落日回声", "Afterglow   ·   电子", Color(0xffb33814)),
    Track("蓝色潮汐", "Tides   ·   梦幻流行", Color(0xff12478b)),
    Track("风吹过花园", "Magnolia   ·   爵士", Color(0xff52691b))
)

private fun time(ms: Int) = "%d:%02d".format(ms / 60000, ms / 1000 % 60)

@Composable
private fun Player() {
    val assets = LocalContext.current.assets
    var index by rememberSaveable { mutableIntStateOf(0) }
    var liked by rememberSaveable { mutableIntStateOf(0) }
    var playing by rememberSaveable { mutableStateOf(false) }
    var elapsed by rememberSaveable { mutableIntStateOf(0) }
    var seek by remember { mutableStateOf<Float?>(null) }
    val track = tracks[index]
    val covers = remember { tracks.indices.map { i ->
        assets.open("$i.jpg").use { BitmapFactory.decodeStream(it).asImageBitmap() }
    } }
    fun select(i: Int) {
        seek = null
        elapsed = 0
        index = (i + tracks.size) % tracks.size
        playing = true
    }
    key(index) {
        val player = remember {
            MediaPlayer().apply {
                setAudioAttributes(AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_MEDIA)
                    .setContentType(AudioAttributes.CONTENT_TYPE_MUSIC).build())
                assets.openFd("$index.mp3").use { setDataSource(it.fileDescriptor, it.startOffset, it.length) }
                prepare()
                if (elapsed > 0) seekTo(elapsed)
            }
        }
        DisposableEffect(player) {
            player.setOnCompletionListener { select(index + 1) }
            onDispose {
                player.setOnCompletionListener(null)
                player.release()
            }
        }
        LaunchedEffect(playing) {
            if (playing) player.start() else player.pause()
            while (playing) {
                if (seek == null) elapsed = player.currentPosition
                delay(150)
            }
        }
        val duration = player.duration.coerceAtLeast(1)
        val progress = seek ?: (elapsed.toFloat() / duration).coerceIn(0f, 1f)
        val bit = 1 shl index
        val saved = liked and bit != 0
var queue by rememberSaveable { mutableStateOf(false) }
        val symbols = MiuixIcons.Symbol
        val accent = when (index) {
            0 -> Color(0xffffb397)
            1 -> Color(0xff9cdbff)
            else -> Color(0xffdeeda0)
        }
        val base = lerp(Color.Black, track.tint, 0.2f)
        BoxWithConstraints(Modifier.fillMaxSize().background(base)) {
            val artHeight = minOf(maxWidth * 1.42f, maxHeight * .68f)
            Image(covers[index], null, Modifier.fillMaxWidth().height(artHeight),
                contentScale = ContentScale.Crop)
            Box(Modifier.fillMaxWidth().height(artHeight).background(Brush.verticalGradient(
                0f to Color.Black.copy(.44f), .25f to Color.Transparent,
                .52f to Color.Transparent, 1f to base)))
            Column(Modifier.fillMaxSize().safeDrawingPadding().padding(horizontal = 26.dp)) {
                Row(Modifier.fillMaxWidth().padding(top = 4.dp), verticalAlignment = Alignment.CenterVertically) {
                    Symbol(symbols.SoundWave, null, Modifier.size(25.dp), tint = Color.White)
                    Spacer(Modifier.width(9.dp))
                    Text("余音", color = Color.White, fontSize = 19.sp, fontWeight = FontWeight.SemiBold)
                    Spacer(Modifier.weight(1f))
                    Control("播放队列", symbols.Playlist) { queue = true }
                }
                Spacer(Modifier.weight(1f))
                Column(Modifier.fillMaxWidth().heightIn(max = this@BoxWithConstraints.maxHeight * .78f)
                    .verticalScroll(rememberScrollState()).padding(bottom = 34.dp)) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Column(Modifier.weight(1f)) {
                            Text(track.title, color = Color.White, fontSize = 35.sp,
                                fontWeight = FontWeight.Bold, lineHeight = 46.sp)
                            Text(track.genre, color = Color.White.copy(.8f), fontSize = 17.sp,
                                modifier = Modifier.padding(top = 4.dp))
                        }
                        Control(if (saved) "取消收藏" else "收藏",
                            if (saved) symbols.FavoritesFill else symbols.Favorites,
                            tint = if (saved) accent else Color.White) { liked = liked xor bit }
                    }
                    Spacer(Modifier.height(28.dp))
                    Slider(value = progress, onValueChange = { seek = it },
                        modifier = Modifier.fillMaxWidth().semantics { contentDescription = "播放进度" },
                        onValueChangeFinished = {
                            elapsed = ((seek ?: progress) * duration).toInt()
                            player.seekTo(elapsed)
                            seek = null
                        },
                        height = 12.dp,
                        colors = SliderDefaults.sliderColors(foregroundColor = accent,
                            backgroundColor = Color.White.copy(alpha = .24f), thumbColor = base))
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                        Text(time((duration * progress).toInt()), color = Color.LightGray)
                        Text(time(duration), color = Color.LightGray)
                    }
                    Spacer(Modifier.height(28.dp))
                    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceEvenly,
                        verticalAlignment = Alignment.CenterVertically) {
                        Control("上一首", symbols.PreviousFill) { select(index - 1) }
                        Control(if (playing) "暂停" else "播放",
                            if (playing) symbols.PauseFill else symbols.PlayFill,
                            background = accent, tint = base) { playing = !playing }
                        Control("下一首", symbols.NextFill) { select(index + 1) }
                    }
                }
            }
        }

        WindowBottomSheet(show = queue, title = "播放队列", onDismissRequest = { queue = false }) {
            tracks.forEachIndexed { i, item ->
                Row(Modifier.fillMaxWidth().clickable {
                    queue = false
                    if (index != i) select(i)
                }.padding(vertical = 10.dp), verticalAlignment = Alignment.CenterVertically) {
                    Image(covers[i], null, Modifier.size(54.dp).clip(RoundedCornerShape(10.dp)))
                    Column(Modifier.padding(start = 14.dp).weight(1f)) {
                        Text(item.title, color = Color.White, fontSize = 18.sp, fontWeight = FontWeight.SemiBold)
                        Text(item.genre, fontSize = 14.sp, color = Color.LightGray)
                    }
                    if (index == i) Symbol(symbols.SoundWave, "当前曲目", Modifier.size(24.dp), tint = accent)
                }
            }
        }
    }
}

@Composable
private fun Control(
    label: String,
    symbol: VariableSymbol,
    tint: Color = Color.White,
    background: Color = Color.Transparent,
    click: () -> Unit
) {
    val primary = background != Color.Transparent
    IconButton(onClick = click, backgroundColor = background, cornerRadius = 30.dp,
        modifier = Modifier.size(if (primary) 84.dp else 52.dp)) {
        Symbol(symbol, label, Modifier.size(if (primary) 40.dp else 30.dp), tint = tint)
    }
}
