import logging

from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException
from selenium.webdriver.support.abstract_event_listener import AbstractEventListener

logger = logging.getLogger("shop.selenium")


class SeleniumEventListener(AbstractEventListener):
    def before_navigate_to(self, url, driver):
        logger.info("Open %s", url)

    def before_find(self, by, value, driver):
        logger.debug("Find by %s: %s", by, value)

    def before_click(self, element, driver):
        logger.debug("Click element %s", element.id)

    def before_change_value_of(self, element, driver):
        logger.debug("Change field %s", element.id)

    def on_exception(self, exception, driver):
        expected = isinstance(exception, (NoSuchElementException, StaleElementReferenceException))
        logger.log(logging.DEBUG if expected else logging.ERROR, "%s", type(exception).__name__)
