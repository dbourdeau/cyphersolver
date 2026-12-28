import PDFKit
let args = CommandLine.arguments
let doc = PDFDocument(url: URL(fileURLWithPath: args[1]))!
let a = Int(args[2])!, b = min(Int(args[3])!, doc.pageCount)
print("PAGES \(doc.pageCount)")
for i in a..<b { if let p = doc.page(at: i), let s = p.string { print("=== \(i)"); print(s) } }
