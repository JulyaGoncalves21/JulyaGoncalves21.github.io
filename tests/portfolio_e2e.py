"""Browser checks: three languages, persistence, responsive layout, case studies and image viewer.

Run a static server on the repository root first, then:
    python tests/portfolio_e2e.py
Optional: PORTFOLIO_URL, PORTFOLIO_SCREENSHOT_DIR (saves full-page captures per viewport and language).
"""

import base64
import json
import os
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait


ROOT = Path(__file__).resolve().parents[1]
BASE_URL = os.getenv("PORTFOLIO_URL", "http://127.0.0.1:8765/")
SCREENSHOT_DIR = os.getenv("PORTFOLIO_SCREENSHOT_DIR")
EDGE_BINARY = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
LANGS = ("en", "pt", "es")
HTML_LANG = {"en": "en", "pt": "pt-BR", "es": "es"}
DIALOGS = ("pricing-dialog", "tower-dialog", "vehicle-dialog", "kaizen-dialog", "analytics-dialog",
           "publication-dialog")
COPY = {lang: json.loads((ROOT / "content" / f"{lang}.json").read_text(encoding="utf-8")) for lang in LANGS}


def nested(content, path):
    value = content
    for key in path.split("."):
        value = value[key]
    return value


def wait(driver, condition, timeout=10):
    WebDriverWait(driver, timeout).until(lambda item: condition(item))


def assert_language(driver, language):
    expected = COPY[language]
    assert driver.find_element(By.TAG_NAME, "html").get_attribute("lang") == HTML_LANG[language]
    for element in driver.find_elements(By.CSS_SELECTOR, "[data-i18n]"):
        key = element.get_attribute("data-i18n")
        assert element.get_attribute("textContent").strip() == nested(expected, key), (language, key)
    for element in driver.find_elements(By.CSS_SELECTOR, "[data-i18n-aria]"):
        key = element.get_attribute("data-i18n-aria")
        assert element.get_attribute("aria-label") == nested(expected, key), (language, key)
    for element in driver.find_elements(By.CSS_SELECTOR, "[data-i18n-alt]"):
        key = element.get_attribute("data-i18n-alt")
        assert element.get_attribute("alt") == nested(expected, key), (language, key)
    for element in driver.find_elements(By.CSS_SELECTOR, "[data-i18n-src]"):
        assert element.get_attribute("src").endswith(f".{language}.svg"), element.get_attribute("src")
    for element in driver.find_elements(By.CSS_SELECTOR, "[data-i18n-list]"):
        items = [li.get_attribute("textContent") for li in element.find_elements(By.TAG_NAME, "li")]
        assert items == nested(expected, element.get_attribute("data-i18n-list")).split(" · "), (language, items)
    assert driver.title == expected["meta"]["title"]
    description = driver.find_element(By.CSS_SELECTOR, 'meta[name="description"]').get_attribute("content")
    assert description == expected["meta"]["description"]
    active = driver.find_element(By.CSS_SELECTOR, f"[data-lang='{language}']")
    assert active.get_attribute("aria-pressed") == "true"
    assert active.get_attribute("aria-current") == "true"


def switch_language(driver, language):
    button = driver.find_element(By.CSS_SELECTOR, f"[data-lang='{language}']")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});", button)
    if not button.is_displayed():
        raise AssertionError("language switch hidden")
    button.click()
    wait(driver, lambda item: item.find_element(By.TAG_NAME, "html").get_attribute("lang") == HTML_LANG[language])
    assert_language(driver, language)


def assert_no_overflow(driver, where):
    overflow = driver.execute_script("return document.documentElement.scrollWidth - window.innerWidth")
    assert overflow <= 1, f"horizontal overflow {overflow}px ({where})"


def assert_cover_images_loaded(driver):
    broken = driver.execute_script("""
        const imgs = [...document.querySelectorAll('.project-card > img')];
        imgs.forEach(i => i.loading = 'eager');
        return imgs.filter(i => i.complete && i.naturalWidth === 0).map(i => i.src);""")
    assert not broken, broken
    wait(driver, lambda item: item.execute_script(
        "return [...document.querySelectorAll('.project-card > img')].every(i => i.complete && i.naturalWidth > 0)"))


def assert_dialogs(driver, language, width):
    for dialog_id in DIALOGS:
        trigger = driver.find_element(By.CSS_SELECTOR, f".project-card [data-dialog='{dialog_id}']")
        driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});", trigger)
        wait(driver, lambda _: trigger.is_displayed() and trigger.is_enabled(), 10)
        trigger.send_keys(Keys.ENTER)
        dialog = driver.find_element(By.ID, dialog_id)
        wait(driver, lambda _: dialog.get_property("open") is True, 5)
        figures = dialog.find_elements(By.CSS_SELECTOR, ".case-gallery figure")
        assert len(figures) >= 3, dialog_id
        for heading in ("case.challenge", "case.contribution", "case.solution", "case.tools", "case.value",
                        "case.learnings"):
            assert dialog.find_elements(By.CSS_SELECTOR, f"[data-i18n='{heading}']"), (dialog_id, heading)
        assert_no_overflow(driver, f"{dialog_id} {width}")

        zoom = dialog.find_element(By.CSS_SELECTOR, "[data-zoom]")
        driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});", zoom)
        zoom.send_keys(Keys.ENTER)
        lightbox = driver.find_element(By.ID, "lightbox")
        wait(driver, lambda _: lightbox.get_property("open") is True, 5)
        image = driver.find_element(By.ID, "lightbox-image")
        wait(driver, lambda item: item.execute_script("return arguments[0].complete && arguments[0].naturalWidth > 0",
                                                      image), 5)
        assert image.get_attribute("src").endswith(f".{language}.svg")
        assert driver.find_element(By.ID, "lightbox-count").text == f"1 / {len(figures)}"
        driver.switch_to.active_element.send_keys(Keys.ARROW_RIGHT)
        wait(driver, lambda item: item.find_element(By.ID, "lightbox-count").text == f"2 / {len(figures)}", 5)
        caption = driver.find_element(By.ID, "lightbox-caption").text
        assert caption == figures[1].find_element(By.TAG_NAME, "figcaption").text
        if SCREENSHOT_DIR and dialog_id == "pricing-dialog":
            driver.save_screenshot(str(Path(SCREENSHOT_DIR) / f"{width}-{language}-lightbox.png"))
        driver.switch_to.active_element.send_keys(Keys.ESCAPE)
        wait(driver, lambda _: lightbox.get_property("open") is False, 5)
        assert dialog.get_property("open") is True, "closing the viewer must keep the case study open"
        assert driver.execute_script("return document.activeElement === arguments[0]", zoom)

        if SCREENSHOT_DIR and language == "en":
            driver.execute_script("arguments[0].scrollTop = 0", dialog)
            driver.save_screenshot(str(Path(SCREENSHOT_DIR) / f"{width}-{dialog_id}.png"))
        driver.switch_to.active_element.send_keys(Keys.ESCAPE)
        wait(driver, lambda _: dialog.get_property("open") is False, 5)
        assert driver.execute_script("return document.activeElement === arguments[0]", trigger)


def full_page(driver, path):
    metrics = driver.execute_cdp_cmd("Page.getLayoutMetrics", {})
    size = metrics["cssContentSize"]
    data = driver.execute_cdp_cmd("Page.captureScreenshot", {
        "format": "png", "captureBeyondViewport": True,
        "clip": {"x": 0, "y": 0, "width": size["width"], "height": size["height"], "scale": 1}})
    Path(path).write_bytes(base64.b64decode(data["data"]))


def run_viewport(width, height):
    options = webdriver.EdgeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-first-run")
    options.add_argument(f"--window-size={width},{height}")
    if EDGE_BINARY.exists():
        options.binary_location = str(EDGE_BINARY)

    driver = webdriver.Edge(options=options)
    try:
        driver.set_window_size(width, height)
        # Headless windows have a minimum width; emulation guarantees the real phone/tablet viewport.
        driver.execute_cdp_cmd("Emulation.setDeviceMetricsOverride", {
            "width": width, "height": height, "deviceScaleFactor": 1, "mobile": width < 900})
        driver.get(f"{BASE_URL}?lang=en")
        wait(driver, lambda item: item.find_element(By.CSS_SELECTOR, "[data-lang='en']").get_attribute(
            "aria-current") == "true")
        assert_language(driver, "en")
        assert_cover_images_loaded(driver)

        menu = driver.find_element(By.CSS_SELECTOR, ".menu-toggle")
        if menu.is_displayed():
            menu.click()
            assert menu.get_attribute("aria-expanded") == "true"
            nav = driver.find_element(By.ID, "site-nav")
            assert "is-open" in nav.get_attribute("class")
            assert all(link.is_displayed() for link in nav.find_elements(By.TAG_NAME, "a"))
            driver.switch_to.active_element.send_keys(Keys.ESCAPE)
            wait(driver, lambda _: menu.get_attribute("aria-expanded") == "false", 5)

        for language in ("pt", "es", "en"):
            switch_language(driver, language)
            assert_cover_images_loaded(driver)
            assert_no_overflow(driver, f"page {language} {width}")
            if SCREENSHOT_DIR:
                output = Path(SCREENSHOT_DIR)
                output.mkdir(parents=True, exist_ok=True)
                driver.execute_script("window.scrollTo(0, 0)")
                full_page(driver, output / f"{width}-{language}-full.png")
            assert_dialogs(driver, language, width)

        switch_language(driver, "es")
        driver.get(BASE_URL)
        wait(driver, lambda item: item.find_element(By.TAG_NAME, "html").get_attribute("lang") == "es")
        assert_language(driver, "es")
        assert "lang=es" in driver.current_url

        featured = driver.find_element(By.CSS_SELECTOR, ".hero-featured [data-dialog='tower-dialog']")
        driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});", featured)
        featured.click()
        tower = driver.find_element(By.ID, "tower-dialog")
        wait(driver, lambda _: tower.get_property("open") is True, 5)
        driver.switch_to.active_element.send_keys(Keys.ESCAPE)
        wait(driver, lambda _: tower.get_property("open") is False, 5)
        switch_language(driver, "en")
    finally:
        driver.quit()


if __name__ == "__main__":
    for size in ((1440, 1000), (834, 1112), (390, 844)):
        run_viewport(*size)
        print(f"viewport {size[0]}x{size[1]}: ok")
    print("portfolio_e2e: PASS (PT/EN/ES, persistence, six case studies, image viewer, desktop, tablet, mobile)")
