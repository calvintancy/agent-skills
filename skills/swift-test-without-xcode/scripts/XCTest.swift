// Minimal stand-in for XCTest, for running XCTest suites on a Mac that has only the Command Line Tools.
@_exported import Foundation
nonisolated(unsafe) public var stubFailures = 0
open class XCTestCase { public init() {} }
struct StubError: Error {}
private func fail(_ line: UInt, _ text: String) { stubFailures += 1; print("FAIL line \(line): \(text)") }
public func XCTAssertEqual<T: Equatable>(_ a: @autoclosure () throws -> T, _ b: @autoclosure () throws -> T, _ m: @autoclosure () -> String = "", file: StaticString = #filePath, line: UInt = #line) {
    do { let x = try a(), y = try b(); if x != y { fail(line, "\(x) != \(y)") } } catch { fail(line, "threw \(error)") }
}
public func XCTAssertEqual<T: FloatingPoint>(_ a: @autoclosure () throws -> T, _ b: @autoclosure () throws -> T, accuracy: T, _ m: @autoclosure () -> String = "", file: StaticString = #filePath, line: UInt = #line) {
    do { let x = try a(), y = try b(); if abs(x - y) > accuracy { fail(line, "\(x) !~ \(y)") } } catch { fail(line, "threw \(error)") }
}
public func XCTAssertNotEqual<T: Equatable>(_ a: @autoclosure () throws -> T, _ b: @autoclosure () throws -> T, _ m: @autoclosure () -> String = "", file: StaticString = #filePath, line: UInt = #line) {
    do { if try a() == b() { fail(line, "values equal") } } catch { fail(line, "threw \(error)") }
}
public func XCTAssertNil(_ a: @autoclosure () throws -> Any?, _ m: @autoclosure () -> String = "", file: StaticString = #filePath, line: UInt = #line) {
    do { if let v = try a() { fail(line, "\(v) is not nil") } } catch { fail(line, "threw \(error)") }
}
public func XCTAssertTrue(_ a: @autoclosure () throws -> Bool, _ m: @autoclosure () -> String = "", file: StaticString = #filePath, line: UInt = #line) {
    do { if try !a() { fail(line, "false") } } catch { fail(line, "threw \(error)") }
}
public func XCTAssertFalse(_ a: @autoclosure () throws -> Bool, _ m: @autoclosure () -> String = "", file: StaticString = #filePath, line: UInt = #line) {
    do { if try a() { fail(line, "true") } } catch { fail(line, "threw \(error)") }
}
public func XCTFail(_ m: String = "", file: StaticString = #filePath, line: UInt = #line) { fail(line, m) }
public func XCTUnwrap<T>(_ a: @autoclosure () throws -> T?, _ m: @autoclosure () -> String = "", file: StaticString = #filePath, line: UInt = #line) throws -> T {
    guard let v = try a() else { fail(line, "nil"); throw StubError() }; return v
}
