import re
from datetime import datetime, timezone
from tempfile import NamedTemporaryFile

from utils.data_reader import ROOT


def capture_screenshot(driver, test_name):
    image = driver.get_screenshot_as_png()
    directory = ROOT / "screenshots"
    directory.mkdir(exist_ok=True)
    name = re.sub(r"[^a-zA-Z0-9_-]", "_", test_name)[:100]
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S_%fZ")
    with NamedTemporaryFile(
        dir=directory, prefix=f"{name}_{timestamp}_", suffix=".png", delete=False
    ) as screenshot:
        screenshot.write(image)
    return screenshot.name, image
