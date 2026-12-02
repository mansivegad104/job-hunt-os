import AppKit
import WebKit
// usage: html2pdf <dir>  — renders every .html in dir to A4 PDF next to it
class Loader: NSObject, WKNavigationDelegate {
  var done = false
  func webView(_ w: WKWebView, didFinish n: WKNavigation!) { done = true }
}
let dir = URL(fileURLWithPath: CommandLine.arguments[1])
let app = NSApplication.shared
let files = try FileManager.default.contentsOfDirectory(at: dir, includingPropertiesForKeys: nil).filter { $0.pathExtension == "html" }
for f in files {
  let w = WKWebView(frame: NSRect(x: 0, y: 0, width: 794, height: 1123))
  let win = NSWindow(contentRect: w.frame, styleMask: [.borderless], backing: .buffered, defer: false)
  win.contentView = w
  let l = Loader(); w.navigationDelegate = l
  w.loadFileURL(f, allowingReadAccessTo: dir)
  while !l.done { RunLoop.current.run(until: Date().addingTimeInterval(0.05)) }
  RunLoop.current.run(until: Date().addingTimeInterval(0.4))
  let out = f.deletingPathExtension().appendingPathExtension("pdf")
  let pi = NSPrintInfo()
  pi.paperSize = NSSize(width: 595.2, height: 841.8)
  pi.topMargin = 0; pi.bottomMargin = 0; pi.leftMargin = 0; pi.rightMargin = 0
  pi.horizontalPagination = .fit; pi.verticalPagination = .automatic
  pi.jobDisposition = .save
  pi.dictionary()[NSPrintInfo.AttributeKey.jobSavingURL] = out
  let op = w.printOperation(with: pi)
  op.showsPrintPanel = false; op.showsProgressPanel = false
  op.view?.frame = w.bounds
  var finished = false
  op.runModal(for: win, delegate: nil, didRun: nil, contextInfo: nil)
  // wait for file
  let start = Date()
  while Date().timeIntervalSince(start) < 15 {
    RunLoop.current.run(until: Date().addingTimeInterval(0.1))
    if let a = try? FileManager.default.attributesOfItem(atPath: out.path), (a[.size] as? Int ?? 0) > 1000 { finished = true; RunLoop.current.run(until: Date().addingTimeInterval(0.5)); break }
  }
  print(f.lastPathComponent, finished ? "ok" : "FAILED")
}
