import XCTest

final class LedgerTests: XCTestCase {
    func testRecord() {
        let app = XCUIApplication()
        app.launchArguments = ["-AppleLanguages", "(zh-Hans)", "-AppleLocale", "zh_CN"]
        app.launch()
        let add = app.buttons["add"]
        XCTAssertTrue(add.waitForExistence(timeout: 15))
        if #available(iOS 26.0, *) {
            XCTAssertTrue(app.descendants(matching: .any)["liquid-glass-dock"].waitForExistence(timeout: 5))
        }
        func record(_ amount: String, _ memo: String, income: Bool = false) {
            add.tap()
            let input = app.textFields["amount"]
            XCTAssertTrue(input.waitForExistence(timeout: 5))
            if income { app.segmentedControls.buttons["收入"].tap() }
            input.tap()
            input.typeText(amount)
            let note = app.textFields["memo"]
            note.tap()
            note.typeText(memo)
            app.buttons["save"].tap()
            XCTAssertTrue(app.buttons["entry-" + memo].waitForExistence(timeout: 6))
        }
        record("3200", "Studio", income: true)
        record("26.50", "Coffee")
        record("42", "Lunch")
        app.terminate()
        app.launch()
        XCTAssertTrue(app.buttons["entry-Lunch"].waitForExistence(timeout: 8))
        XCTAssertTrue(app.staticTexts["¥ 3131.50"].exists)
        app.buttons["上个月"].tap()
        XCTAssertTrue(app.staticTexts["本月还没有记录"].waitForExistence(timeout: 4))
        app.buttons["下个月"].tap()
        app.buttons["entry-Lunch"].tap()
        app.buttons["删除记录"].tap()
        app.buttons["确认删除"].tap()
        XCTAssertTrue(app.staticTexts["¥ 3173.50"].waitForExistence(timeout: 5))
    }
}
