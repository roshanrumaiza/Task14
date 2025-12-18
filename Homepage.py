
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

#creating class Homepage
class Homepage():
    #creating method and initializing the created attributes
    def __init__(self,driver):
        #finding the below locator using Xpath and storing the locator in the attribute
        self.email_locator=(By.XPATH,"//input[@placeholder='Enter your mail']")
        self.password_locator=(By.XPATH,"//input[@type='password']")
        self.sign_in_locator=(By.XPATH,"//button[@type='submit']")
        self.error_msg_locator=(By.XPATH,"//p[text()='*Incorrect email!']")
        self.wait = WebDriverWait(driver,10)

    #creating a method for validating username and password displayed or not ,also using explicit wait
    def validate_username_password_displayed(self):
        username_field_displayed=self.wait.until(expected_conditions.visibility_of_element_located(self.email_locator)).is_displayed()
        password_field_displayed=self.wait.until(expected_conditions.visibility_of_element_located(self.password_locator)).is_displayed()
        if username_field_displayed and password_field_displayed is True:
            return True
        else:
            return False

    #creating a method to test for valid login and passing the inputs accordingly and returning the title to the method
    def valid_login(self,driver):
        self.wait.until(expected_conditions.visibility_of_element_located(self.email_locator)).send_keys('rosharumaiza@gmail.com')
        driver.find_element(*self.password_locator).send_keys('Ammhal@123*')
        self.wait.until(expected_conditions.element_to_be_clickable(self.sign_in_locator)).click()
        return driver.title

    #creating a method for validating if the submit button is working
    def validate_submit_button(self,driver):
        self.wait.until(expected_conditions.visibility_of_element_located(self.email_locator)).send_keys(
            'rosharumaiza@gmail.com')
        driver.find_element(*self.password_locator).send_keys('Ammhal@123*')
        self.wait.until(expected_conditions.element_to_be_clickable(self.sign_in_locator)).click()
        return driver.title

    #creating a method for validating the invalid login and writing the steps and capturing error message displayed
    def invalid_login(self,driver):
        driver.find_element(*self.email_locator).send_keys('rosha')
        driver.find_element(*self.password_locator).send_keys('Ammhal@123*')
        driver.find_element(*self.sign_in_locator).click()
        error_msg=self.wait.until(expected_conditions.visibility_of_element_located(self.error_msg_locator)).text
        return error_msg
