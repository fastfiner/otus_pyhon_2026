from abc import ABC, abstractmethod
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage(ABC):
    def __init__(self, driver, base_url, path=""):
        self.driver = driver
        self.base_url = base_url
        self.path = path
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(f"{self.base_url}{self.path}")

    def is_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def is_clickable(self, locator):    
        return self.wait.until(EC.element_to_be_clickable(locator))
  
    @abstractmethod
    def check_elements(self):
        """Каждая страница обязана реализовать проверку своих элементов"""
        pass
