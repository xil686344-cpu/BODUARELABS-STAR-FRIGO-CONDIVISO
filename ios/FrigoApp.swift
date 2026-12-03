import SwiftUI

struct FrigoItem: Identifiable, Codable {
    var id = UUID()
    var name: String
    var qty: String
    var expiry: String
    var box: String
}

final class FrigoStore: ObservableObject {
    @Published var items: [FrigoItem] = []
    private var url: URL {
        FileManager.default.urls(for: .documentDirectory, in: .userDomainMask)[0]
            .appendingPathComponent("frigo-condiviso.json")
    }
    init() { load() }
    func load() {
        guard let d = try? Data(contentsOf: url),
              let v = try? JSONDecoder().decode([FrigoItem].self, from: d) else { return }
        items = v
    }
    func save() {
        if let d = try? JSONEncoder().encode(items) { try? d.write(to: url) }
    }
    func add(name: String, qty: String, expiry: String, box: String) {
        items.append(FrigoItem(name: name, qty: qty, expiry: expiry, box: box))
        save()
    }
    func remove(at offsets: IndexSet) {
        items.remove(atOffsets: offsets)
        save()
    }
}

@main
struct FrigoApp: App {
    var body: some Scene {
        WindowGroup {
            ContentView()
        }
    }
}

struct ContentView: View {
    @StateObject private var store = FrigoStore()
    @State private var name = ""
    @State private var qty = ""
    @State private var expiry = ""
    @State private var box = "casa"
    var body: some View {
        NavigationView {
            VStack {
                List {
                    ForEach(store.items) { it in
                        VStack(alignment: .leading) {
                            Text(it.name).font(.headline)
                            Text("\(it.qty) · scade \(it.expiry.isEmpty ? "-" : it.expiry) · \(it.box)")
                                .font(.caption)
                        }
                    }
                    .onDelete { store.remove(at: $0) }
                }
                HStack {
                    TextField("Alimento", text: $name)
                    TextField("Qtà", text: $qty)
                    Button("Aggiungi") {
                        guard !name.isEmpty else { return }
                        store.add(name: name, qty: qty, expiry: expiry, box: box)
                        name = ""; qty = ""
                    }
                }.padding()
                HStack {
                    TextField("Scad. AAAA-MM-GG", text: $expiry)
                    TextField("Box", text: $box)
                }.padding([.leading, .trailing, .bottom])
            }
            .navigationTitle("Frigo condiviso")
        }
    }
}
