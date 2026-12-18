import pytest


@pytest.mark.usefixtures("page_instance", "screenshot_on_failure")
class BaseTest:
    pass
