// Recadrage + agrandissement : swift crop.swift ENTREE SORTIE x y largeur hauteur [facteur]
// (x, y depuis le coin haut-gauche, en pixels de l'image d'origine ; facteur d'agrandissement, défaut 3)
import AppKit
let a = CommandLine.arguments
let rep = NSBitmapImageRep(data: NSImage(contentsOfFile: a[1])!.tiffRepresentation!)!
let (x, y, w, h) = (Int(a[3])!, Int(a[4])!, Int(a[5])!, Int(a[6])!)
let f = a.count > 7 ? Double(a[7])! : 3.0
let cg = rep.cgImage!.cropping(to: CGRect(x: x, y: y, width: w, height: h))!
let W = Int(Double(cg.width) * f), H = Int(Double(cg.height) * f)
let ctx = CGContext(data: nil, width: W, height: H, bitsPerComponent: 8, bytesPerRow: 0,
                    space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
ctx.interpolationQuality = .high
ctx.draw(cg, in: CGRect(x: 0, y: 0, width: W, height: H))
let out = NSBitmapImageRep(cgImage: ctx.makeImage()!)
try! out.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: a[2]))
