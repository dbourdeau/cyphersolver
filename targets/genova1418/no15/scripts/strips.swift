// strips.swift: cut one page into overlapping enlarged strips. usage: strips <src> <outdir> <yoffset> <height> <step> <scale>
import Foundation
import CoreGraphics
import ImageIO
let a = CommandLine.arguments
let s=CGImageSourceCreateWithURL(URL(fileURLWithPath:a[1]) as CFURL,nil)!, im=CGImageSourceCreateImageAtIndex(s,0,nil)!
let y0=Double(a[3])!,h=Double(a[4])!,st=Double(a[5])!,k=Double(a[6])!, w=Double(im.width)
var y=y0, i=1
while y < Double(im.height)-60 {
  for (n,x0) in [("L",0.23),("R",0.57)] {
    let r=CGRect(x:w*x0,y:y,width:w*0.43,height:h).intersection(CGRect(x:0,y:0,width:im.width,height:im.height))
    let c=im.cropping(to:r)!; let W=Int(r.width*k),H=Int(r.height*k)
    let ctx=CGContext(data:nil,width:W,height:H,bitsPerComponent:8,bytesPerRow:0,space:CGColorSpaceCreateDeviceRGB(),bitmapInfo:CGImageAlphaInfo.noneSkipLast.rawValue)!
    ctx.interpolationQuality = .high; ctx.draw(c,in:CGRect(x:0,y:0,width:W,height:H))
    let u=URL(fileURLWithPath:a[2]+String(format:"/s%02d_%@.jpg",i,n)); if FileManager.default.fileExists(atPath:u.path) { fatalError("exists") }
    let d=CGImageDestinationCreateWithURL(u as CFURL,"public.jpeg" as CFString,1,nil)!
    CGImageDestinationAddImage(d,ctx.makeImage()!,[kCGImageDestinationLossyCompressionQuality:0.88] as CFDictionary); CGImageDestinationFinalize(d)
  }
  y+=st; i+=1
}
