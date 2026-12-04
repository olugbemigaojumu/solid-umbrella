from selenium import webdriver
import time
import pytest

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        driver.get("https://grocerymate.masterschool.com/auth")

    def login(self, username, password):
        self.driver.find_element_by_id("username").send_keys(username)


class HomePage:
    def __init__(self, driver):
        self.driver = driver

    def logout(self):
        self.driver.find_element_by_id("logout").click()


def test_login():
    pass

if __name__ == "__main__":
    pytest.main()

