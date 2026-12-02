from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

PROMISED_DOWN = 150
PROMISED_UP = 30

Y_EMAIL = "your_email@example.com"
Y_PASSWORD = "your_password"


class InternetSpeedTwitterBot:

    def __init__(self):
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_experimental_option("detach", True)

        self.driver = webdriver.Chrome(options=chrome_options)

        self.down = 0
        self.up = 0

    def get_internet_speed(self):

        self.driver.get("https://www.speedtest.net/")

        wait = WebDriverWait(self.driver, 20)

        try:
            cookie_button = wait.until(
                EC.element_to_be_clickable(
                    (By.ID, "onetrust-accept-btn-handler")
                )
            )
            cookie_button.click()
        except:
            pass

        go_button = wait.until(
            EC.element_to_be_clickable(
                (By.CLASS_NAME, "start-text")
            )
        )

        go_button.click()

        print("Running speed test...")
        time.sleep(70)

        self.down = self.driver.find_element(
            By.CLASS_NAME,
            "download-speed"
        ).text

        self.up = self.driver.find_element(
            By.CLASS_NAME,
            "upload-speed"
        ).text

        print(f"Download Speed: {self.down}")
        print(f"Upload Speed: {self.up}")

    def tweet_at_provider(self):

        self.driver.get(
            "https://app.100daysofpython.dev/services/y/login"
        )

        wait = WebDriverWait(self.driver, 10)

        email = wait.until(
            EC.presence_of_element_located(
                (By.NAME, "email")
            )
        )

        email.send_keys(Y_EMAIL)

        password = self.driver.find_element(
            By.NAME,
            "password"
        )

        password.send_keys(Y_PASSWORD)

        login_button = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR,
                 ".y-btn-primary.y-login-submit")
            )
        )

        login_button.click()

        print("Logged in successfully")

        # Wait for home page to load
        time.sleep(3)

        tweet_message = (
            f"My internet speed is only "
            f"{self.down} Mbps down and "
            f"{self.up} Mbps up, while I'm paying for "
            f"{PROMISED_DOWN} Mbps down and "
            f"{PROMISED_UP} Mbps up!"
        )

        # Find tweet text area
        tweet_box = wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "textarea")
            )
        )

        tweet_box.send_keys(tweet_message)

        # Find post button
        post_button = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR,
                 ".y-btn-primary")
            )
        )

        post_button.click()

        print("Tweet posted successfully!")


bot = InternetSpeedTwitterBot()

bot.get_internet_speed()
bot.tweet_at_provider()