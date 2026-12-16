import os
import re
from pathlib import Path
from uuid import uuid4

import pytest
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.support.ui import WebDriverWait

from config.config import DEFAULT_TIMEOUT


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-extensions")
    if os.getenv("HEADLESS", "1") != "0":
        options.add_argument("--headless=new")
    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(0)
    browser.wait = WebDriverWait(browser, DEFAULT_TIMEOUT)
    try:
        yield browser
    finally:
        try:
            browser.quit()
        except WebDriverException:
            pass


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not (report.failed or report.passed):
        return
    browser = item.funcargs.get("driver")
    if browser is None:
        return
    worker = getattr(item.config, "workerinput", {}).get("workerid", "main")
    safe_id = re.sub(r"[^A-Za-z0-9_.-]+", "_", item.nodeid)[:100]
    folder = "failed" if report.failed else "success"
    label = "failure" if report.failed else "success"
    path = (Path(__file__).resolve().parent.parent / "SCREENSHOTS" / folder
            / f"{safe_id}_{worker}_{uuid4().hex}.png")
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        if browser.save_screenshot(str(path)):
            report.sections.append((f"{label} screenshot", str(path)))
    except (OSError, WebDriverException) as exc:
        report.sections.append((f"{label} screenshot capture error", str(exc)))
