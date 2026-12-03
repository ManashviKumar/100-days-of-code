from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import ElementClickInterceptedException
from time import sleep


class InstaFollower:

    def __init__(self):
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_experimental_option("detach", True)

        self.driver = webdriver.Chrome(options=chrome_options)

    def login(self):
        self.driver.get("https://app.100daysofpython.dev/services/share-a-naan/welcome")

        email = self.driver.find_element(By.NAME, value="username")
        email.send_keys("manashvikumar13@gmail.com")

        password = self.driver.find_element(By.NAME, value="password")
        password.send_keys("xN-8NKY89FTtsv-5")

        signup = self.driver.find_element(
            By.CSS_SELECTOR,
            value=".naan-btn-primary.naan-welcome-submit"
        )
        signup.click()

    def find_followers(self):
        # Go to target Instagram page
        self.driver.get("https://www.instagram.com/chefsteps/")
        sleep(5)

        # Click followers link
        followers_link = self.driver.find_element(
            By.PARTIAL_LINK_TEXT,
            "followers"
        )
        followers_link.click()
        sleep(3)

        # Locate the popup window
        popup = self.driver.find_element(
            By.XPATH,
            "//div[@role='dialog']//div[contains(@style,'overflow')]"
        )

        # Scroll the popup several times
        for _ in range(10):
            self.driver.execute_script(
                "arguments[0].scrollTop = arguments[0].scrollHeight;",
                popup
            )
            sleep(2)

    def follow(self):
        # Find all follow buttons
        follow_buttons = self.driver.find_elements(
            By.CSS_SELECTOR,
            "button"
        )

        for button in follow_buttons:
            try:
                if button.text == "Follow":
                    button.click()
                    sleep(1)

            except ElementClickInterceptedException:
                # Click Cancel if unfollow popup appears
                cancel_button = self.driver.find_element(
                    By.XPATH,
                    "//button[text()='Cancel']"
                )
                cancel_button.click()
                sleep(1)


bot = InstaFollower()
bot.login()
bot.find_followers()
bot.follow()
