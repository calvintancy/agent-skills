import Carbon

let arguments = CommandLine.arguments
let flags: [String: Int] = ["ctrl": controlKey, "opt": optionKey, "shift": shiftKey, "cmd": cmdKey]
guard arguments.count == 3, let code = UInt32(arguments[1]), code < 128 else {
    print("Usage: hotkey-probe virtual-key-code modifiers")
    exit(2)
}
let parts = arguments[2].split(separator: ",", omittingEmptySubsequences: false)
let bits = parts.compactMap { flags[String($0)] }
guard !bits.isEmpty, bits.count == parts.count else {
    print("Supply comma-separated modifiers from ctrl, opt, shift and cmd.")
    exit(2)
}
var ref: EventHotKeyRef?
let status = RegisterEventHotKey(code, UInt32(bits.reduce(0, |)),
                                 EventHotKeyID(signature: 0x50524F42, id: 1),
                                 GetApplicationEventTarget(), OptionBits(kEventHotKeyExclusive), &ref)
if let ref {
    let result = UnregisterEventHotKey(ref)
    guard result == noErr else {
        print("Unregistration failed with status \(result)")
        exit(1)
    }
}
switch status {
case noErr: print("Registration succeeded temporarily.")
case OSStatus(eventHotKeyExistsErr): print("A registration conflict was reported.")
default:
    print("Registration failed with status \(status)")
    exit(1)
}
