import SwiftUI
import ImageIO

struct Shot: Identifiable, Hashable {
    let id: Int
    let title: String
    let album: String

    static let all = [
        Shot(id: 0, title: "雪峰初照", album: "山野"),
        Shot(id: 1, title: "潮汐", album: "水岸"),
        Shot(id: 2, title: "夏日山丘", album: "草木"),
        Shot(id: 3, title: "沙脊", album: "山野"),
        Shot(id: 4, title: "林间雾", album: "草木"),
        Shot(id: 5, title: "静水", album: "水岸"),
        Shot(id: 6, title: "风中花田", album: "草木"),
        Shot(id: 7, title: "山下小屋", album: "山野"),
        Shot(id: 8, title: "落日余晖", album: "水岸")
    ]

    var image: CGImage? {
        guard let file = Bundle.main.url(forResource: String(id), withExtension: "webp", subdirectory: "photos"),
              let source = CGImageSourceCreateWithURL(file as CFURL, nil) else { return nil }
        return CGImageSourceCreateImageAtIndex(source, 0, nil)
    }
}

@MainActor final class Library: ObservableObject {
    @Published var favorites = Set([0, 4, 8])
    let images = Shot.all.map { $0.image }
}

struct Picture: View {
    @EnvironmentObject var library: Library
    let shot: Shot
    var fit = false

    var body: some View {
        if let image = library.images[shot.id] {
            Image(decorative: image, scale: 1)
                .resizable()
                .aspectRatio(contentMode: fit ? .fit : .fill)
                .accessibilityLabel(shot.title)
        } else {
            ContentUnavailableView("照片加载失败", systemImage: "photo")
        }
    }
}

struct Favorite: View {
    @EnvironmentObject var library: Library
    let shot: Shot

    var body: some View {
        let liked = library.favorites.contains(shot.id)
        Button {
            if liked { library.favorites.remove(shot.id) }
            else { library.favorites.insert(shot.id) }
        } label: {
            Image(systemName: liked ? "heart.fill" : "heart")
                .foregroundStyle(liked ? Color.pink : Color.primary)
                .frame(minWidth: 44, minHeight: 44)
        }
        .accessibilityLabel(liked ? "取消收藏" : "收藏")
        .buttonStyle(.plain)
    }
}

#if os(iOS)
struct CollectionView: View {
    @EnvironmentObject var library: Library
    var title: String
    var items: [Shot]
    var featured = false
    @State private var path: [Shot] = []
    @State private var album = "全部"

    var body: some View {
        let visible = items.filter { album == "全部" || $0.album == album }
        NavigationStack(path: $path) {
            ScrollView {
                VStack(alignment: .leading, spacing: 18) {
                    if featured, let cover = items.first {
                        Button { path.append(cover) } label: {
                            Color.clear.aspectRatio(1.08, contentMode: .fit)
                                .overlay { Picture(shot: cover) }
                                .overlay {
                                    LinearGradient(colors: [.clear, .black.opacity(0.78)],
                                                   startPoint: .center, endPoint: .bottom)
                                }
                                .overlay(alignment: .bottomLeading) {
                                    VStack(alignment: .leading, spacing: 5) {
                                        Text("今日精选").font(.subheadline.weight(.semibold))
                                        Text(cover.title).font(.largeTitle.bold())
                                    }.foregroundStyle(.white).padding(22)
                                }
                                .clipShape(RoundedRectangle(cornerRadius: 26, style: .continuous))
                        }
                        .buttonStyle(.plain)
                        .overlay(alignment: .topTrailing) {
                            Favorite(shot: cover).background(.regularMaterial, in: Circle()).padding(14)
                        }
                        Text("浏览照片").font(.title2.bold()).padding(.top, 6)
                        Picker("按相册筛选", selection: $album) {
                            ForEach(["全部", "山野", "水岸", "草木"], id: \.self) { Text($0) }
                        }.pickerStyle(.segmented)
                    }
                    LazyVGrid(columns: [GridItem(.adaptive(minimum: 98), spacing: 3)], spacing: 3) {
                        ForEach(visible) { shot in
                            Button { path.append(shot) } label: {
                                Color.clear.aspectRatio(1, contentMode: .fit)
                                    .overlay { Picture(shot: shot) }
                                    .clipped()
                                    .overlay(alignment: .bottomTrailing) {
                                        if library.favorites.contains(shot.id) {
                                            Image(systemName: "heart.fill").foregroundStyle(.white)
                                                .shadow(radius: 3).padding(7)
                                        }
                                    }
                            }
                            .buttonStyle(.plain)
                            .accessibilityLabel(shot.title)
                        }
                    }
                    .clipShape(RoundedRectangle(cornerRadius: 15))
                }
                .padding(.horizontal, 18)
                .padding(.vertical, 12)
            }
            .overlay {
                if items.isEmpty {
                    ContentUnavailableView("暂无照片", systemImage: "photo.on.rectangle")
                }
            }
            .navigationTitle(title)
            .navigationDestination(for: Shot.self) { shot in
                Picture(shot: shot, fit: true)
                    .frame(maxWidth: .infinity, maxHeight: .infinity)
                    .background(Color.black)
                    .navigationTitle(shot.title)
                    .navigationBarTitleDisplayMode(.inline)
                    .toolbar { Favorite(shot: shot) }
                    .toolbar(.hidden, for: .tabBar)
            }
        }
    }
}

struct Browser: View {
    @EnvironmentObject var library: Library
    @State private var query = ""

    var body: some View {
        let matches = Shot.all.filter { query.isEmpty || ($0.title + $0.album).contains(query) }
        TabView {
            CollectionView(title: "图库", items: Shot.all, featured: true)
                .tabItem { Label("图库", systemImage: "photo.stack") }
            CollectionView(title: "个人收藏", items: Shot.all.filter { library.favorites.contains($0.id) })
                .tabItem { Label("收藏", systemImage: "heart") }
            CollectionView(title: "搜索", items: matches)
                .searchable(text: $query, prompt: "照片或相册")
                .tabItem { Label("搜索", systemImage: "magnifyingglass") }
        }
    }
}
#else
struct Browser: View {
    @EnvironmentObject var library: Library
    @State private var selected: Shot? = Shot.all.first
    @State private var query = ""
    @State private var showInfo = true
    @State private var onlyFavorites = false

    var body: some View {
        let visible = Shot.all.filter {
            (!onlyFavorites || library.favorites.contains($0.id)) &&
            (query.isEmpty || ($0.title + $0.album).contains(query))
        }
        NavigationSplitView {
            List(visible, selection: $selected) { shot in
                HStack(spacing: 12) {
                    Picture(shot: shot).frame(width: 64, height: 50)
                        .clipShape(RoundedRectangle(cornerRadius: 6))
                    VStack(alignment: .leading) {
                        Text(shot.title).font(.headline)
                        Text(shot.album).foregroundStyle(.secondary)
                    }
                }.tag(shot)
            }
            .navigationTitle("图库")
            .navigationSplitViewColumnWidth(min: 210, ideal: 250)
            .searchable(text: $query)
            .safeAreaInset(edge: .bottom) {
                Toggle("只看收藏", isOn: $onlyFavorites).padding()
            }
        } detail: {
            if let shot = selected, visible.contains(shot) {
                Picture(shot: shot, fit: true)
                    .frame(maxWidth: .infinity, maxHeight: .infinity)
                    .background(Color.black)
                    .navigationTitle(shot.title)
                    .toolbar {
                        Favorite(shot: shot)
                        Button("照片信息", systemImage: "info.circle") { showInfo.toggle() }
                    }
                    .inspector(isPresented: $showInfo) {
                        VStack(alignment: .leading, spacing: 14) {
                            Text(shot.title).font(.title.bold())
                            LabeledContent("相册", value: shot.album)
                            if let image = library.images[shot.id] {
                                LabeledContent("原图", value: "\(image.width) × \(image.height)")
                            }
                            Spacer()
                        }.padding(22)
                    }
            } else {
                ContentUnavailableView("选择一张照片", systemImage: "photo")
            }
        }
        .onChange(of: visible) { _, next in
            if let selected, next.contains(selected) { return }
            selected = next.first
        }
        .frame(minWidth: 820, minHeight: 520)
    }
}
#endif

@main
struct FieldNotes: App {
    @StateObject private var library = Library()

    var body: some Scene {
        WindowGroup { Browser().environmentObject(library) }
    }
}
