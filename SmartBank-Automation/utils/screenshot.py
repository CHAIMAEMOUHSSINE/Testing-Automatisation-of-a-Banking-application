"""Screenshot helpers."""


def save_screenshot(driver, path: str) -> None:
    driver.save_screenshot(path)
