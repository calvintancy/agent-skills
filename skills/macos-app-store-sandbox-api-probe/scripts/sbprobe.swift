import ApplicationServices
import Foundation

let hasSandboxHint = ProcessInfo.processInfo.environment["APP_SANDBOX_CONTAINER_ID"] != nil
print("started=true sandboxEnvironmentPresent=\(hasSandboxHint)")
print("accessibilityTrusted=\(AXIsProcessTrusted())")
