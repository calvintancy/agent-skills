import Foundation
import SystemConfiguration

// Do not print interface details, hardware addresses or configuration values.
let interfaces = SCNetworkInterfaceCopyAll()
print("interfacesAvailable=\(CFArrayGetCount(interfaces) > 0)")
if let store = SCDynamicStoreCreate(nil, "Probe" as CFString, nil, nil) {
    let keys = SCDynamicStoreCopyKeyList(store, "State:/Network/Interface/.*" as CFString)
    print("storeAvailable=true keyQuerySucceeded=\(keys != nil)")
} else {
    print("storeAvailable=false error=\(SCError())")
}
