// Stellt eine eingescannte/fotografierte Handschrift frei: dunkle Striche → Deckkraft, weißer Grund → transparent.
// Schneidet eng zu und verkleinert auf die gewünschte Höhe. Ergebnis: schwarze PNG mit Alphakanal
// (im Editor wird sie per CSS-Maske beliebig eingefärbt).
// Aufruf: swift werkzeuge/handschrift-freistellen.swift <bild> <ziel.png> [hoehe=240] [verstaerken=0]
import AppKit

let a = CommandLine.arguments
guard a.count >= 3, let quelle = NSImage(contentsOfFile: a[1]),
      let cg = quelle.cgImage(forProposedRect: nil, context: nil, hints: nil) else { print("Bild nicht lesbar"); exit(1) }
let zielHoehe = a.count > 3 ? Int(a[3]) ?? 240 : 240
let w = cg.width, h = cg.height
var px = [UInt8](repeating: 0, count: w * h * 4)
let cs = CGColorSpaceCreateDeviceRGB()
let ctx = CGContext(data: &px, width: w, height: h, bitsPerComponent: 8, bytesPerRow: w * 4, space: cs, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
ctx.setFillColor(CGColor(red: 1, green: 1, blue: 1, alpha: 1)); ctx.fill(CGRect(x: 0, y: 0, width: w, height: h))
ctx.draw(cg, in: CGRect(x: 0, y: 0, width: w, height: h))

// Deckkraft aus Helligkeit, mit weicher Kante (Papiergrau wird ausgeblendet)
var alpha = [UInt8](repeating: 0, count: w * h)
var minX = w, minY = h, maxX = -1, maxY = -1
for y in 0..<h { for x in 0..<w {
  let i = (y * w + x) * 4
  let l = 0.299 * Double(px[i]) + 0.587 * Double(px[i + 1]) + 0.114 * Double(px[i + 2])
  let d = max(0, min(1, (225 - l) / 175))   // > 225 = Papier, < 50 = voller Strich
  let v = UInt8(d * 255)
  alpha[y * w + x] = v
  if v > 20 { minX = min(minX, x); maxX = max(maxX, x); minY = min(minY, y); maxY = max(maxY, y) }
}}
guard maxX >= 0 else { print("Keine Schrift gefunden"); exit(1) }

// Optional: Striche verstärken (4. Argument = Radius in Pixeln des Originals), getrennter Maximumfilter
let dicke = a.count > 4 ? Int(a[4]) ?? 0 : 0
if dicke > 0 {
  var tmp = alpha
  for y in 0..<h { for x in 0..<w { var m: UInt8 = 0; for d in -dicke...dicke { let xx = x + d; if xx >= 0 && xx < w { m = max(m, alpha[y * w + xx]) } }; tmp[y * w + x] = m } }
  for y in 0..<h { for x in 0..<w { var m: UInt8 = 0; for d in -dicke...dicke { let yy = y + d; if yy >= 0 && yy < h { m = max(m, tmp[yy * w + x]) } }; alpha[y * w + x] = m } }
  minX = max(0, minX - dicke); minY = max(0, minY - dicke); maxX = min(w - 1, maxX + dicke); maxY = min(h - 1, maxY + dicke)
}
let rand = 4
minX = max(0, minX - rand); minY = max(0, minY - rand); maxX = min(w - 1, maxX + rand); maxY = min(h - 1, maxY + rand)
let cw = maxX - minX + 1, ch = maxY - minY + 1

// Ausschnitt als schwarze Fläche mit Alpha
var out = [UInt8](repeating: 0, count: cw * ch * 4)
for y in 0..<ch { for x in 0..<cw { out[(y * cw + x) * 4 + 3] = alpha[(y + minY) * w + (x + minX)] } }
let octx = CGContext(data: &out, width: cw, height: ch, bitsPerComponent: 8, bytesPerRow: cw * 4, space: cs, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
let ausschnitt = octx.makeImage()!

// Verkleinern
let th = min(zielHoehe, ch), tw = Int((Double(cw) * Double(th) / Double(ch)).rounded())
let sctx = CGContext(data: nil, width: tw, height: th, bitsPerComponent: 8, bytesPerRow: tw * 4, space: cs, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
sctx.interpolationQuality = .high
sctx.draw(ausschnitt, in: CGRect(x: 0, y: 0, width: tw, height: th))
let rep = NSBitmapImageRep(cgImage: sctx.makeImage()!)
try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: a[2]))
print("→ \(a[2]): \(tw) × \(th) px (Ausschnitt \(cw) × \(ch))")
