import Foundation
import CoreGraphics
import ImageIO
let a=CommandLine.arguments
let s=CGImageSourceCreateWithURL(URL(fileURLWithPath:a[1]) as CFURL,nil)!
let im=CGImageSourceCreateImageAtIndex(s,0,nil)!
let x=Int(a[2])!,y=Int(a[3])!,w=Int(a[4])!,h=Int(a[5])!,k=Int(a[6])!
let c=im.cropping(to:CGRect(x:x,y:y,width:w,height:h))!
let ctx=CGContext(data:nil,width:c.width*k,height:c.height*k,bitsPerComponent:8,bytesPerRow:0,space:CGColorSpaceCreateDeviceRGB(),bitmapInfo:CGImageAlphaInfo.noneSkipLast.rawValue)!
ctx.interpolationQuality = .high
ctx.draw(c,in:CGRect(x:0,y:0,width:c.width*k,height:c.height*k))
if FileManager.default.fileExists(atPath:a[7]) { print("existe deja"); exit(1) }
let d=CGImageDestinationCreateWithURL(URL(fileURLWithPath:a[7]) as CFURL,"public.png" as CFString,1,nil)!
CGImageDestinationAddImage(d,ctx.makeImage()!,nil); CGImageDestinationFinalize(d)
