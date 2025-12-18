import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

#creating conftest file
@pytest.fixture
def setup():
    #initializing the browser
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    #maximizing the window
    driver.maximize_window()
    #go to the required URL
    driver.get('https://v2.zenclass.in/')
    #yield pauses and checks if all the above steps are completed and continues the execution from line next to yield
    yield driver
    #closing browser
    driver.quit()
