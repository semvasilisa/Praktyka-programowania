import unittest # library for testing 
from selenium import webdriver # library for browser interactions
from selenium.webdriver.common.by import By # library to access elements of the website 

# methods for tests
class TestCase(unittest.TestCase):
    # test - open browser 
    def setUp(self):
        self.driver = webdriver.Edge()

    # test - close browser 
    def tearDown(self) :
        self.driver.close()

class InputTesting(TestCase):
    # url address of the website
    BLOG_URL = "https://login.pwr.edu.pl/auth/realms/pwr.edu.pl/protocol/cas/login?service=https%3A%2F%2Fweb.usos.pwr.edu.pl%2Fkontroler.php%3F_action%3Dlogowaniecas%2Findex%26callback%3DK7YyNrVS0s%252FOzyspys9JLdIryCiwj09MLsnMz7PNSy0v1k9JTUsszSlRsgYA1b13cdb0d7334391c68808b06c4faa6fd8041b7e&locale=pl"
    INPUT_NAME = "username" # 'name' field of the text field
    BUTTON_NAME = "clear" # 'name' of the button 

    def test_input_value(self):
        self.driver.get(self.BLOG_URL) # open url

        # find 'username' filed
        try:
            login_box = self.driver.find_element( by = By.NAME , value = self.INPUT_NAME )
        except Exception:
            self.fail("Login input not found !")

        # robot writes down 'your_username' in the text filed
        login_box.send_keys("your_username")

        # compare values in 'input field' and expected value 
        inputValue = login_box.get_attribute("value")
        self.assertEqual("your_username", inputValue )

        #----------------------------------------------
        # find button on the website 
        try:
            clear_button = self.driver.find_element( by = By.NAME , value = self.BUTTON_NAME )
        except Exception:
            self.fail("Clear button not found !")

        # robot clicks the button
        clear_button.click()
        
        # compare values in the input filed after cleaning it with expected empty filed 
        inputValuAfter = login_box.get_attribute("value")
        self.assertEqual("", inputValuAfter )


# if __name__ == " __main__ ":
    
unittest.main()