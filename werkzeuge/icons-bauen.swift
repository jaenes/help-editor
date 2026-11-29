// Erzeugt die App-Symbole der Web-App aus dem HeLP-Baum.
// Aufruf: swift werkzeuge/icons-bauen.swift werkzeuge/assets/baum-gross.png web-app/icons
import AppKit

let args = CommandLine.arguments
let quelle = NSImage(contentsOfFile: args[1])!
let ziel = args[2]

func symbol(_ groesse: CGFloat, rand: CGFloat, rund: Bool, datei: String) {
    let bild = NSImage(size: NSSize(width: groesse, height: groesse))
    bild.lockFocus()
    NSGraphicsContext.current?.imageInterpolation = .high
    NSColor.clear.set()
    NSRect(x: 0, y: 0, width: groesse, height: groesse).fill()
    let flaeche = NSRect(x: 0, y: 0, width: groesse, height: groesse)
    NSColor.white.set()
    if rund {
        let r = groesse * 0.06
        NSBezierPath(roundedRect: flaeche.insetBy(dx: r, dy: r), xRadius: groesse * 0.2, yRadius: groesse * 0.2).fill()
    } else {
        flaeche.fill()
    }
    let innen = groesse * (1 - 2 * rand)
    let q = quelle.size
    let s = min(innen / q.width, innen / q.height)
    let w = q.width * s, h = q.height * s
    quelle.draw(in: NSRect(x: (groesse - w) / 2, y: (groesse - h) / 2, width: w, height: h))
    bild.unlockFocus()
    let rep = NSBitmapImageRep(data: bild.tiffRepresentation!)!
    try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: "\(ziel)/\(datei)"))
    print("→", datei)
}

symbol(192, rand: 0.17, rund: true, datei: "icon-192.png")
symbol(512, rand: 0.17, rund: true, datei: "icon-512.png")
symbol(512, rand: 0.24, rund: false, datei: "maskable-512.png")
symbol(180, rand: 0.13, rund: false, datei: "apple-touch-icon.png")
symbol(64, rand: 0.08, rund: true, datei: "favicon-64.png")
