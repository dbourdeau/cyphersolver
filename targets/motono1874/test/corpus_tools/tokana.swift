// Convert Japanese text (kanji + kana) to katakana with the system's Japanese tokenizer (Latin transcription of each
// token, then Latin -> Katakana). usage: tokana <in.txt> <out.txt>. Lines are kept; non-Japanese characters dropped.
import Foundation
let a = CommandLine.arguments
let text = try! String(contentsOfFile: a[1], encoding: .utf8)
var out = ""
for line in text.components(separatedBy: "\n") {
  let s = line as CFString
  let tok = CFStringTokenizerCreate(nil, s, CFRangeMake(0, CFStringGetLength(s)), kCFStringTokenizerUnitWord, Locale(identifier: "ja") as CFLocale)
  var res = ""
  while CFStringTokenizerAdvanceToNextToken(tok) != [] {
    if let lat = CFStringTokenizerCopyCurrentTokenAttribute(tok, kCFStringTokenizerAttributeLatinTranscription) as? String {
      let m = NSMutableString(string: lat)
      CFStringTransform(m, nil, kCFStringTransformLatinKatakana, false)
      res += (m as String)
    }
  }
  let filtered = res.unicodeScalars.filter { ($0.value >= 0x30A1 && $0.value <= 0x30FA) || $0.value == 0x30FC }
  out += String(String.UnicodeScalarView(filtered)) + "\n"
}
try! out.write(toFile: a[2], atomically: true, encoding: .utf8)
