import base64
import os

import pytest
import pytest_html
import requests
from pytest_metadata.plugin import metadata_key
from selenium import webdriver

from utils.logger import configure_file_logging, logger
from utils.screenshots import capture_screenshot


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Ejecuta Chrome sin ventana")


def pytest_configure(config):
    config.stash[metadata_key].update({
        "Navegador": "Chrome",
        "Modo UI": "Headless" if config.getoption("--headless") else "Visible",
    })


def pytest_sessionstart(session):
    session.config._qa_log_handler = configure_file_logging()
    logger.info("Inicio de ejecución")


def pytest_sessionfinish(session, exitstatus):
    logger.info("Fin de ejecución (código %s)", exitstatus)
    handler = session.config._qa_log_handler
    logger.removeHandler(handler)
    handler.close()


def pytest_html_report_title(report):
    report.title = "Proyecto Final de Automatización QA"


@pytest.fixture(scope="session")
def base_url():
    return os.getenv("UI_BASE_URL", "https://www.saucedemo.com").rstrip("/")


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    chrome_binary = os.getenv("CHROME_BINARY")
    if chrome_binary:
        options.binary_location = chrome_binary
    options.add_argument("--window-size=1440,1000")
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    if request.config.getoption("--headless"):
        options.add_argument("--headless")
    browser = webdriver.Chrome(options=options)
    try:
        browser.set_page_load_timeout(30)
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def api_request():
    base_url = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com").rstrip("/")
    with requests.Session() as session:
        def send(method, path, **kwargs):
            logger.info("API %s %s", method, path)
            try:
                response = session.request(method, f"{base_url}{path}", timeout=(10, 20), **kwargs)
            except requests.RequestException as error:
                logger.error("API %s %s falló (%s)", method, path, type(error).__name__)
                raise
            logger.info("API %s %s → %s (%s)", method, path, response.status_code, response.elapsed)
            return response

        yield send


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if not report.failed:
        return
    logger.error("Falló %s durante %s (%s)", item.nodeid, report.when, call.excinfo.typename)
    if not item.get_closest_marker("ui"):
        return
    browser = item.funcargs.get("driver")
    if browser is None:
        logger.warning("WebDriver no disponible para capturar %s", item.nodeid)
        return
    try:
        path, image = capture_screenshot(browser, item.name)
        logger.info("Captura guardada en %s", path)
        report.extras = [
            *getattr(report, "extras", []),
            pytest_html.extras.png(base64.b64encode(image).decode("ascii"), name="Captura UI"),
        ]
    except Exception as error:
        logger.warning("No se pudo capturar %s (%s)", item.nodeid, type(error).__name__)
