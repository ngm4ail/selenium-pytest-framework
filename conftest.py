print("CONFTST LOADED")
import os
import pytest
from utils.driver_setup import get_driver


@pytest.fixture
def driver():
    driver = get_driver()
    yield driver
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    print("HOOK CALLED:", report.when,report.outcome)

    if report.when == "call" and report.failed:
        print("TAKING SCREENSHOT")

        driver = item.funcargs.get("driver")
        
        if driver:
            screenshot_path = os.path.join(
                os.getcwd(),
                "screenshots",
                f"failure_{int(time.time())}.png"

            )
            driver.save_screenshot(screenshot_path)
            print("SCREENSHOT SAVED:", screenshot_path)
        else:
            print("NO DRIVER FOUND")
    