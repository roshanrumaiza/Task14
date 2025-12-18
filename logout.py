import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions


#creating the class Logout
class Logout():
    #creating method and initializing the attributes, finding the required locators and storing it in the attributes
    def __init__(self,driver):
        self.profile_click_icon_locator = (By.XPATH, "//img[@id='profile-click-icon']")
        self.logout_locator = (By.XPATH,"//div[text()='Log out']")
        self.pop_up_locator=(By.XPATH,"//button[@class='custom-close-button']")
        self.wait = WebDriverWait(driver,10)

    #creating method for validating the logout functionality
    def logout(self,driver):
        self.wait.until(expected_conditions.element_to_be_clickable(self.pop_up_locator)).click()
        self.wait.until(expected_conditions.element_to_be_clickable(self.profile_click_icon_locator)).click()
        self.wait.until(expected_conditions.element_to_be_clickable(self.logout_locator)).click()
        time.sleep(2)
        return driver.current_url






