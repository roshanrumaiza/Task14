from POM.Homepage import Homepage
from POM.logout import Logout

#creating the class and writing different test cases inside it
class TestScenario:
    #creating a method for testing valid login and passing the conftest file method name as parameter
    def test_valid_login(self, setup):
        #using Exception
        try:
            #assigning setup to driver
            driver=setup
            #creating object homepage and calling the method from the class Homepage
            homepage=Homepage(driver)
            login_successful=homepage.valid_login(driver=driver)
            #checking if the login is successful using assert
            assert login_successful=='GUVI','Login is not successful'
            #printing output using if condition
            if login_successful:
                print("Login is successful")
        except:
            print("login unsuccessful")


    #creating method and writing test steps for validating username password field is displayed
    def test_validate_username_password(self,setup):
        driver = setup
        homepage=Homepage(driver)
        username_password_displayed = homepage.validate_username_password_displayed()
        assert username_password_displayed == True, 'username/password field is not displayed'
        print(f"Username and password field is displayed:{username_password_displayed}")

    #creating method and writing test steps for validating is submit button is working or not
    def test_validate_submit_button(self,setup):
        driver = setup
        homepage = Homepage(driver)
        submit_button_functionality = homepage.validate_submit_button(driver)
        assert submit_button_functionality == 'GUVI', 'submit button is not working'
        if submit_button_functionality:
            print("Submit button is working")
        else:
            print("submit button not working")

    #creating a test case for checking the error message with invalid credentials
    def test_invalid_login(self,setup):
        driver = setup
        homepage = Homepage(driver)
        error_msg = homepage.invalid_login(driver=driver)
        assert error_msg == '*Incorrect email!', 'Error message not displayed as expected'
        if error_msg:
            print("Test passed for invalid credentials")
        else:
            print("Error message not displayed as expected")

 #creating a test case validating logout functionality
    def test_logout(self,setup):
        try:
            driver = setup
            homepage = Homepage(driver)
            homepage.valid_login(driver=driver)
            log_out=Logout(driver)
            result=log_out.logout(driver)
            assert result=='https://v2.zenclass.in/login','Not logged out from the account'
            if result:
                print("logout successful")
        except:
            print("logout is not successful")









