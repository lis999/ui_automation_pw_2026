import os
import re
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

from pages.cart_page import CartPage
from pages.desks_page import DesksPage
from pages.home_page import HomePage
from pages.product_office_page import ProductOfficePage


def pytest_addoption(parser):
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="run in headless mode",
    )
    parser.addoption(
        "--timeout",
        action="store",
        default=15000,
        type=int,
        help="default Playwright timeout in milliseconds",
    )


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


def _safe_artifact_name(nodeid: str) -> str:
    return re.sub(r"[^\w.-]+", "_", nodeid)

@pytest.fixture(scope="function")
def driver(request):
    is_headless = request.config.getoption("--headless") or os.getenv("CI")
    timeout_ms = request.config.getoption("--timeout")
    artifacts_root = Path("test-results")
    screenshot_dir = artifacts_root / "screenshots"
    trace_dir = artifacts_root / "traces"
    video_dir = artifacts_root / "videos"
    for output_dir in (screenshot_dir, trace_dir, video_dir):
        output_dir.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=bool(is_headless))
        context = browser.new_context(
            viewport={"width": 1920, "height": 1080},
            record_video_dir=str(video_dir),
        )
        context.tracing.start(screenshots=True, snapshots=True, sources=True)
        page = context.new_page()
        page.set_default_timeout(timeout_ms)
        page.set_default_navigation_timeout(timeout_ms)
        yield page

        failed_in_setup = bool(getattr(request.node, "rep_setup", None) and request.node.rep_setup.failed)
        failed_in_call = bool(getattr(request.node, "rep_call", None) and request.node.rep_call.failed)
        if failed_in_setup or failed_in_call:
            artifact_name = _safe_artifact_name(request.node.nodeid)
            page.screenshot(path=str(screenshot_dir / f"{artifact_name}.png"), full_page=True)
            context.tracing.stop(path=str(trace_dir / f"{artifact_name}.zip"))
        else:
            context.tracing.stop()

        page.close()
        context.close()
        browser.close()


@pytest.fixture()
def home_page(driver):
    return HomePage(driver)


@pytest.fixture()
def cart_page(driver):
    return CartPage(driver)


@pytest.fixture()
def desks_page(driver):
    return DesksPage(driver)


@pytest.fixture()
def product_office_page(driver):
    return ProductOfficePage(driver)
