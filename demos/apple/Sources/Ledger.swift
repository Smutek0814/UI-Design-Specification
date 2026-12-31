import SwiftUI


private let green = Color(red: 0.03, green: 0.36, blue: 0.29)
private let paper = Color(uiColor: UIColor { traits in
    traits.userInterfaceStyle == .dark ? .systemBackground : UIColor(red: 0.956, green: 0.965, blue: 0.944, alpha: 1)
})
private let accent = Color(uiColor: UIColor { traits in
    traits.userInterfaceStyle == .dark ? .systemMint : UIColor(red: 0.03, green: 0.36, blue: 0.29, alpha: 1)
})
private let groups = ["餐饮", "交通", "购物", "生活", "工资", "其他"]
private let icons = ["fork.knife", "tram.fill", "bag.fill", "house.fill", "briefcase.fill", "square.grid.2x2"]
private let tints: [Color] = [.orange, .blue, .purple, .pink, accent, .indigo]

private func money(_ cents: Int) -> String {
    String(format: "%@%ld.%02ld", cents < 0 ? "−" : "", abs(cents) / 100, abs(cents) % 100)
}

private struct Entry: Codable, Identifiable, Equatable {
    var id = UUID()
    let date: Date
    let category: Int
    let cents: Int
    let memo: String
}

private func parse(_ input: String) -> Int? {
    let value = input.replacingOccurrences(of: ",", with: ".")
    guard value.range(of: #"^[0-9]{1,9}(\.[0-9]{1,2})?$"#, options: .regularExpression) != nil else { return nil }
    let parts = value.components(separatedBy: ".")
    let cents = Int(parts[0])! * 100 + Int(((parts.count == 2 ? parts[1] : "") + "00").prefix(2))!
    return cents > 0 ? cents : nil
}

@main
struct LedgerApp: App {
    var body: some Scene {
        WindowGroup {
            Ledger().tint(accent)
                .environment(\.locale, Locale(identifier: "zh_CN"))
        }
    }
}

private struct Ledger: View {
    @AppStorage("ledger.v1") private var saved = Data("[]".utf8)
    @Environment(\.accessibilityReduceMotion) private var reduced
    @State private var month = Date()
    @State private var editing = false
    @State private var selected: Entry?
    @State private var error = false
    private var entries: [Entry]? { try? JSONDecoder().decode([Entry].self, from: saved) }
    private var visible: [Entry] {
        (entries ?? []).filter { Calendar.current.isDate($0.date, equalTo: month, toGranularity: .month) }
    }

    private func persist(_ next: [Entry]) -> Bool {
        guard let data = try? JSONEncoder().encode(next) else { error = true; return false }
        saved = data
        return true
    }

    private func move(_ step: Int) {
        let cal = Calendar.current
        guard let start = cal.dateInterval(of: .month, for: month)?.start,
              let next = cal.date(byAdding: .month, value: step, to: start) else { return }
        withAnimation(reduced ? nil : .easeOut(duration: 0.22)) { month = next }
    }

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(alignment: .leading, spacing: 22) {
                    Text(month, format: .dateTime.year().month(.wide))
                        .font(.title.bold()).accessibilityAddTraits(.isHeader)
                    Summary(rows: visible)
                    Text("收支明细").font(.title2.bold())
                    if entries == nil {
                        Text("账本读取失败，已停止写入。").foregroundStyle(.red)
                    } else if visible.isEmpty {
                        ContentUnavailableView("本月还没有记录", systemImage: "book.closed", description: Text("点下方的记一笔，添加第一条收支。"))
                    }
                    ForEach(visible) { row in
                        Button { selected = row } label: {
                            HStack(spacing: 14) {
                                Image(systemName: icons[row.category]).frame(width: 44, height: 44)
                                    .foregroundStyle(tints[row.category]).background(tints[row.category].opacity(0.13), in: Circle())
                                VStack(alignment: .leading, spacing: 5) {
                                    Text(row.memo.isEmpty ? groups[row.category] : row.memo).font(.headline)
                                    Text(row.date, format: .dateTime.month().day()).font(.caption).foregroundStyle(.secondary)
                                }
                                Spacer()
                                Text((row.cents > 0 ? "+" : "") + money(row.cents)).monospacedDigit()
                                    .fontWeight(.semibold).foregroundStyle(row.cents > 0 ? accent : Color.primary)
                            }.contentShape(Rectangle())
                        }.buttonStyle(.plain).accessibilityIdentifier("entry-" + row.memo)
                    }
                }.padding(.horizontal, 20).padding(.bottom, 18)
                    .animation(reduced ? nil : .easeOut(duration: 0.2), value: visible)
            }
            .background(paper).navigationTitle("小账").navigationBarTitleDisplayMode(.inline)
            .safeAreaInset(edge: .bottom) {
                LedgerDock(month: month, move: move, add: { editing = true }, canAdd: entries != nil)
            }
            .sheet(isPresented: $editing) {
                EntryForm(month: month) { row in
                    guard let all = entries else { return false }
                    return persist([row] + all)
                }
            }
            .sheet(item: $selected) { row in
                NavigationStack {
                    List {
                        LabeledContent("金额", value: "¥ " + money(row.cents))
                        LabeledContent("分类", value: groups[row.category])
                        LabeledContent("备注", value: row.memo.isEmpty ? "无" : row.memo)
                        LabeledContent("日期", value: row.date.formatted(date: .numeric, time: .omitted))
                        DeleteButton {
                            if let all = entries, persist(all.filter { $0.id != row.id }) { selected = nil }
                        }
                    }.navigationTitle("账单详情").navigationBarTitleDisplayMode(.inline)
                        .toolbar { Button("关闭") { selected = nil } }
                }.presentationDetents([.medium, .large])
            }
            .alert("保存失败，请重试", isPresented: $error) { Button("好") {} }
        }
    }
}

// Keep glass on the floating controls so the ledger itself stays readable.
private struct LedgerDock: View {
    let month: Date
    let move: (Int) -> Void
    let add: () -> Void
    let canAdd: Bool
    @Environment(\.accessibilityReduceTransparency) private var opaque
    @Environment(\.dynamicTypeSize) private var typeSize

    private var monthControl: some View {
        HStack(spacing: 0) {
            Button { move(-1) } label: {
                Image(systemName: "chevron.left").frame(width: 48, height: 50).contentShape(Rectangle())
            }.accessibilityLabel("上个月")
            Text(month, format: .dateTime.month(.abbreviated))
                .font(.headline).lineLimit(1).minimumScaleFactor(0.7)
                .frame(minWidth: 48).accessibilityLabel(month.formatted(.dateTime.year().month(.wide)))
            Button { move(1) } label: {
                Image(systemName: "chevron.right").frame(width: 48, height: 50).contentShape(Rectangle())
            }.accessibilityLabel("下个月")
        }.buttonStyle(.plain).foregroundStyle(.primary)
    }

    private var compose: some View {
        Button(action: add) {
            Label("记一笔", systemImage: "plus")
                .font(.headline).lineLimit(1).minimumScaleFactor(0.75)
                .frame(maxWidth: .infinity, minHeight: 32)
        }.buttonBorderShape(.capsule).disabled(!canAdd).accessibilityIdentifier("add")
    }

    var body: some View {
        let layout = typeSize.isAccessibilitySize
            ? AnyLayout(VStackLayout(spacing: 12)) : AnyLayout(HStackLayout(spacing: 14))
        Group {
            if #available(iOS 26.0, *), !opaque {
                GlassEffectContainer(spacing: 10) {
                    layout {
                        monthControl.glassEffect(.regular, in: Capsule())
                        compose.buttonStyle(.glassProminent).tint(green)
                    }
                }
                .accessibilityElement(children: .contain)
                .accessibilityIdentifier("liquid-glass-dock")
            } else {
                layout {
                    monthControl.background(Color(uiColor: .secondarySystemBackground), in: Capsule())
                    compose.buttonStyle(.borderedProminent).tint(green)
                }.padding(6).background(Color(uiColor: .systemBackground), in: RoundedRectangle(cornerRadius: 32))
            }
        }
        .frame(maxWidth: 480).padding(.horizontal, 18).padding(.vertical, 10)
    }
}

private struct DeleteButton: View {
    let remove: () -> Void
    @State private var confirming = false
    var body: some View {
        Button("删除记录", role: .destructive) { confirming = true }
            .confirmationDialog("确认删除这笔记录？", isPresented: $confirming, titleVisibility: .visible) {
                Button("确认删除", role: .destructive, action: remove)
                Button("取消", role: .cancel) {}
            }
    }
}

private struct Summary: View {
    let rows: [Entry]
    var body: some View {
        let income = rows.reduce(0) { $0 + max($1.cents, 0) }
        let spent = rows.reduce(0) { $0 - min($1.cents, 0) }
        VStack(alignment: .leading, spacing: 12) {
            Text("本月结余  ·  CNY").font(.subheadline)
            Text("¥ " + money(income - spent)).font(.system(size: 39, weight: .medium, design: .rounded))
                .monospacedDigit().minimumScaleFactor(0.55).lineLimit(1)
            HStack {
                Text("收入  " + money(income))
                Spacer()
                Text("支出  " + money(spent))
            }.font(.subheadline.monospacedDigit())
            if spent > 0 {
                Divider().overlay(.white.opacity(0.4))
                ForEach(groups.indices, id: \.self) { i in
                    let part = rows.filter { $0.category == i && $0.cents < 0 }.reduce(0) { $0 - $1.cents }
                    if part > 0 {
                        HStack {
                            Text(groups[i])
                            ProgressView(value: Double(part), total: Double(spent)).tint(.mint)
                            Text(money(part) + String(format: " · %.1f%%", Double(part) * 100 / Double(spent)))
                        }.font(.caption.monospacedDigit()).accessibilityElement(children: .combine)
                    }
                }
            } else { Text("本月暂无支出").font(.footnote) }
        }.padding(22).foregroundStyle(.white).background(green, in: RoundedRectangle(cornerRadius: 28))
    }
}

private struct EntryForm: View {
    let month: Date
    let save: (Entry) -> Bool
    @Environment(\.dismiss) private var dismiss
    @State private var income = false
    @State private var category = 0
    @State private var amount = ""
    @State private var memo = ""
    @State private var problem = ""
    @State private var submitted = false

    var body: some View {
        NavigationStack {
            Form {
                Picker("类型", selection: $income) {
                    Text("支出").tag(false)
                    Text("收入").tag(true)
                }.pickerStyle(.segmented).onChange(of: income) { _, value in category = value ? 4 : 0 }
                Section("金额 · 人民币") {
                    TextField("0.00", text: $amount).keyboardType(.decimalPad)
                        .font(.largeTitle.monospacedDigit()).accessibilityIdentifier("amount")
                    if !problem.isEmpty { Text(problem).foregroundStyle(.red) }
                }
                Picker("分类", selection: $category) {
                    ForEach(groups.indices, id: \.self) { i in
                        Label(groups[i], systemImage: icons[i]).tag(i)
                    }
                }
                TextField("备注（选填）", text: $memo).accessibilityIdentifier("memo")
            }.navigationTitle("记一笔").navigationBarTitleDisplayMode(.inline)
                .toolbar {
                    ToolbarItem(placement: .cancellationAction) { Button("取消") { dismiss() } }
                    ToolbarItem(placement: .confirmationAction) {
                        Button("保存") {
                            guard !submitted else { return }
                            guard let cents = parse(amount) else {
                                problem = "请输入正金额，整数最多九位，小数最多两位"
                                return
                            }
                            let cal = Calendar.current
                            let date = cal.isDate(Date(), equalTo: month, toGranularity: .month) ? Date() : cal.dateInterval(of: .month, for: month)!.start
                            submitted = save(Entry(date: date, category: category, cents: income ? cents : -cents, memo: memo))
                            if submitted { dismiss() } else { problem = "保存失败，请重试" }
                        }.disabled(submitted).accessibilityIdentifier("save").modifier(ConfirmStyle())
                    }
                }
        }
    }
}

private struct ConfirmStyle: ViewModifier {
    @ViewBuilder func body(content: Content) -> some View {
        if #available(iOS 26.0, *) {
            content.buttonStyle(.glassProminent).tint(green)
        } else {
            content
        }
    }
}
