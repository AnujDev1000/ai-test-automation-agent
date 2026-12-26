
from datetime import datetime

from playwright.sync_api import sync_playwright, expect
from app.models.test_models import TestStep
from app.agents.url_security import validate_target_url
from pathlib import Path
from uuid import uuid4


# Save screenshots inside backend/reports/screenshots
SCREENSHOT_DIR = (
    Path(__file__).resolve().parents[2]
    / "reports"
    / "screenshots"
)

def execute_test_steps(url: str, steps: list[TestStep]):
    results = []
    screenshot_path = None

    with sync_playwright() as p:
        validate_target_url(url)
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_default_timeout(10000)
        # Security: validate every browser request
        def guard_request(route):
            request_url = route.request.url

            try:
                validate_target_url(request_url)
                route.continue_()
            except ValueError as error:
                 print(f"REQUEST BLOCKED: {request_url}")
                 print(f"REASON: {error}")
                 route.abort()

        page.route("**/*", guard_request)
        try:
            for step in steps:
                try:
                    if step.action == "goto":
                        page.goto(url, wait_until="domcontentloaded")

                    elif step.action == "fill":
                        locator = get_locator(page, step)
                        locator.fill(step.value or "")

                    elif step.action == "click":
                        locator = get_locator(page, step)
                        locator.click()

                    elif step.action == "expect_visible":
                        locator = get_locator(page, step)
                        assert locator.is_visible()

                    elif step.action == "expect_text":
                        locator = get_locator(page, step)
                        assert step.value in locator.inner_text()

                    elif step.action == "expect_url":
                        assert step.value in page.url

                    elif step.action == "select_option":
                        locator = get_locator(page, step)
                        locator.select_option(step.value)

                    elif step.action == "check":
                        get_locator(page, step).check()

                    elif step.action == "uncheck":
                        get_locator(page, step).uncheck()

                    elif step.action == "expect_visible":
                        expect(get_locator(page, step)).to_be_visible(timeout=10000)

                    elif step.action == "expect_hidden":
                        expect(get_locator(page, step)).to_be_hidden(timeout=10000)

                    elif step.action == "expect_not_visible":
                        expect(get_locator(page, step)).to_be_hidden(timeout=10000)

                    results.append({
                        "step": step.description,
                        "status": "passed"
                    })
                except Exception as error:
                     # Capture screenshot when a step fails
                    SCREENSHOT_DIR.mkdir(
                        parents=True, exist_ok=True
                    )
                    
                    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

                    screenshot_path = (
                        SCREENSHOT_DIR
                        / f"failure_{timestamp}_{uuid4().hex[:8]}.png"
                    )

                    
                    try:
                        page.screenshot(
                            path=str(screenshot_path),
                            full_page=True
                        )
                        saved_path = str(screenshot_path)
                    except Exception:
                        saved_path = None
                    
                    results.append({
                        "step": step.description,
                        "status": "failed",
                        "error": (
                            f"{type(error).__name__}: {str(error)} | "
                            f"Action: {step.action} | "
                            f"Locator: {step.locator}"
                        ),
                        "screenshot": saved_path    
                    })
                    break

        finally:
            browser.close()

    return {
        "status": (
            "failed" if any(r["status"] == "failed" for r in results)
            else "passed"
        ),
        "results": results
    }


def get_locator(page, step: TestStep):

    strategy = step.locator_strategy
    locator = step.locator

    if not locator:
        raise ValueError("Locator is required for this action")

    if strategy == "role":
        return page.get_by_role(
            locator,
            name=step.locator_name
        )

    elif strategy == "label":
        return page.get_by_label(locator)

    elif strategy == "placeholder":
        return page.get_by_placeholder(locator)

    elif strategy == "text":
        return page.get_by_text(locator)

    elif strategy == "css":
        return page.locator(locator)

    raise ValueError(f"Unsupported locator strategy: {strategy}")