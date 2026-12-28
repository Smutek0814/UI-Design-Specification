import SwiftUI
import AVFoundation
import Combine
#if os(iOS)
import MediaPlayer
#endif

struct Track: Identifiable {
    let id: Int
    let title: String
    let genre: String
    let tint: Color
    let cover: Image

    init(_ id: Int, _ title: String, _ genre: String, _ tint: Color) {
        self.id = id
        self.title = title
        self.genre = genre
        self.tint = tint
        let url = Bundle.main.url(forResource: String(id), withExtension: "jpg", subdirectory: "media")!
        #if os(iOS)
        cover = Image(uiImage: UIImage(contentsOfFile: url.path)!)
        #else
        cover = Image(nsImage: NSImage(contentsOf: url)!)
        #endif
    }
}

@MainActor final class Deck: NSObject, ObservableObject, AVAudioPlayerDelegate {
    let tracks = [
        Track(0, "落日回声", "电子 · Afterglow", Color(red: 0.76, green: 0.23, blue: 0.09)),
        Track(1, "蓝色潮汐", "梦幻流行 · Tides", Color(red: 0.06, green: 0.30, blue: 0.61)),
        Track(2, "风吹过花园", "爵士 · Magnolia", Color(red: 0.32, green: 0.43, blue: 0.13))
    ]
    @Published var index = 0
    @Published var playing = false
    @Published var position = 0.0
    @Published var duration = 0.0
    @Published var dragging = false
    @Published var liked = Set<Int>()
    @Published var error = false
    private var audio: AVAudioPlayer?
    var track: Track { tracks[index] }

    override init() {
        super.init()
        load(0, autoplay: false)
    }

    func load(_ next: Int, autoplay: Bool = true) {
        audio?.stop()
        audio = nil
        playing = false
        position = 0
        duration = 0
        dragging = false
        index = (next + tracks.count) % tracks.count
        guard let url = Bundle.main.url(forResource: String(index), withExtension: "mp3", subdirectory: "media"),
              let player = try? AVAudioPlayer(contentsOf: url) else {
            error = true
            return
        }
        audio = player
        player.delegate = self
        player.prepareToPlay()
        duration = player.duration
        error = false
        if autoplay { toggle() }
    }

    func toggle() {
        guard let audio else { return }
        if audio.isPlaying { audio.pause() } else { error = !audio.play() }
        playing = audio.isPlaying
    }

    func refresh() {
        guard let audio, !dragging else { return }
        position = audio.currentTime
        playing = audio.isPlaying
    }

    nonisolated func audioPlayerDidFinishPlaying(_ player: AVAudioPlayer, successfully flag: Bool) {
        Task { @MainActor in
            guard player === self.audio else { return }
            if flag { self.load(self.index + 1) }
            else { self.playing = false; self.error = true }
        }
    }

    func seek(_ editing: Bool) {
        if !editing { audio?.currentTime = position }
        dragging = editing
    }
}

struct Queue: View {
    @ObservedObject var deck: Deck
    var close: () -> Void

    var body: some View {
        List(deck.tracks) { item in
            Button {
                deck.load(item.id)
                close()
            } label: {
                HStack(spacing: 14) {
                    item.cover.resizable().frame(width: 52, height: 52).clipShape(RoundedRectangle(cornerRadius: 7))
                    VStack(alignment: .leading, spacing: 4) {
                        Text(item.title).font(.headline)
                        Text(item.genre).font(.subheadline).foregroundStyle(.secondary)
                    }
                    Spacer()
                    if item.id == deck.index {
                        Image(systemName: "waveform").accessibilityLabel("当前曲目")
                    }
                }
                .contentShape(Rectangle())
                .padding(.vertical, 5)
            }.buttonStyle(.plain)
        }
    }
}

struct Player: View {
    @ObservedObject var deck: Deck
    @State private var showQueue = false
    @Environment(\.accessibilityReduceMotion) private var reduced
    private let timer = Timer.publish(every: 0.2, on: .main, in: .common).autoconnect()

    func time(_ value: Double) -> String {
        let seconds = max(0, Int(value.rounded()))
        return String(format: "%d:%02d", seconds / 60, seconds % 60)
    }

    var controls: some View {
        VStack(spacing: 18) {
            HStack {
                VStack(alignment: .leading, spacing: 5) {
                    Text(deck.track.title).font(.title.bold())
                    Text(deck.track.genre).font(.body).opacity(0.83)
                }
                Spacer()
                Button {
                    if !deck.liked.insert(deck.index).inserted { deck.liked.remove(deck.index) }
                } label: {
                    Image(systemName: deck.liked.contains(deck.index) ? "heart.fill" : "heart")
                        .font(.title2).frame(width: 46, height: 46)
                }.accessibilityLabel(deck.liked.contains(deck.index) ? "取消收藏" : "收藏")
            }
            VStack(spacing: 2) {
                Slider(value: $deck.position, in: 0...max(0.1, deck.duration), onEditingChanged: deck.seek)
                    .tint(.white)
                    .accessibilityLabel("播放进度")
                    .accessibilityValue(time(deck.position))
                HStack {
                    Text(time(deck.position))
                    Spacer()
                    Text("−" + time(deck.duration - deck.position))
                }.font(.footnote.monospacedDigit()).opacity(0.85)
            }
            HStack {
                Button { deck.load(deck.index - 1) } label: {
                    Image(systemName: "backward.fill").frame(width: 52, height: 52)
                }.accessibilityLabel("上一首")
                Spacer()
                Button { deck.toggle() } label: {
                    Image(systemName: deck.playing ? "pause.fill" : "play.fill")
                        .font(.largeTitle).frame(width: 78, height: 78)
                        .foregroundStyle(.black).background(.white, in: Circle())
                }.accessibilityLabel(deck.playing ? "暂停" : "播放")
                .keyboardShortcut(.space, modifiers: [])
                Spacer()
                Button { deck.load(deck.index + 1) } label: {
                    Image(systemName: "forward.fill").frame(width: 52, height: 52)
                }.accessibilityLabel("下一首")
            }.font(.title).padding(.horizontal, 18)
            if deck.error { Button("重新加载音频") { deck.load(deck.index) } }
        }
    }

    var body: some View {
        GeometryReader { proxy in
            let wide = proxy.size.width > proxy.size.height
            ScrollView {
                VStack(spacing: 12) {
                    #if os(iOS)
                    HStack {
                        Image(systemName: "waveform")
                        Text("正在播放").font(.headline)
                        Spacer()
                        Button { showQueue = true } label: {
                            Image(systemName: "list.bullet").font(.title3).frame(width: 44, height: 44)
                        }.accessibilityLabel("播放队列")
                    }
                    #endif
                    Spacer(minLength: 8)
                    let layout = wide ? AnyLayout(HStackLayout(spacing: 44)) : AnyLayout(VStackLayout(spacing: 38))
                    layout {
                        deck.track.cover.resizable().scaledToFit()
                            .frame(maxWidth: wide ? proxy.size.width * 0.42 : min(510, proxy.size.height * 0.49))
                            .clipShape(RoundedRectangle(cornerRadius: 16, style: .continuous))
                            .shadow(color: .black.opacity(0.32), radius: 24, y: 14)
                            .id(deck.index)
                            .accessibilityLabel(deck.track.title)
                        controls.frame(maxWidth: 510)
                    }
                    Spacer(minLength: 24)
                    #if os(iOS)
                    HStack {
                        Image(systemName: "speaker.fill")
                        VolumeControl().frame(height: 44)
                        Image(systemName: "speaker.wave.3.fill")
                    }.font(.footnote)
                    #endif
                }
                .padding(.horizontal, wide ? 36 : 28)
                .padding(.vertical, 12)
                .frame(maxWidth: .infinity, minHeight: proxy.size.height)
            }
        }
        .foregroundStyle(.white)
        .buttonStyle(.plain)
        .background {
            LinearGradient(colors: [deck.track.tint, deck.track.tint.opacity(0.47), .black],
                           startPoint: .topLeading, endPoint: .bottomTrailing)
                .background(Color.black)
                .ignoresSafeArea()
        }
        .animation(reduced ? nil : .easeInOut(duration: 0.35), value: deck.index)
        .onReceive(timer) { _ in deck.refresh() }
        #if os(iOS)
        .sheet(isPresented: $showQueue) {
            NavigationStack {
                Queue(deck: deck) { showQueue = false }
                    .navigationTitle("播放队列")
                    .navigationBarTitleDisplayMode(.inline)
                    .toolbar { Button("完成") { showQueue = false } }
            }.presentationDetents([.medium, .large])
        }
        #endif
    }
}

#if os(iOS)
struct VolumeControl: UIViewRepresentable {
    func makeUIView(context: Context) -> MPVolumeView { MPVolumeView() }
    func updateUIView(_ view: MPVolumeView, context: Context) {}
}
#endif

@main
struct FieldNotes: App {
    var body: some Scene {
        WindowGroup { Root() }
    }
}

struct Root: View {
    @StateObject private var deck = Deck()

    var body: some View {
        #if os(iOS)
        Player(deck: deck)
        #else
        NavigationSplitView {
            Queue(deck: deck) {}
                .navigationTitle("播放队列")
                .navigationSplitViewColumnWidth(min: 228, ideal: 260)
        } detail: { Player(deck: deck) }
        .frame(minWidth: 710, minHeight: 560)
        #endif
    }
}
