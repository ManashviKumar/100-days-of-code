#autofill signup

from selenium import webdriver
from selenium.webdriver.common.by import By


chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://app.100daysofpython.dev/")

#search firstname,lastname and email and enter details
email=driver.find_element(By.NAME,value="email")
email.send_keys("jdnjd@gmail.com")

password=driver.find_element(By.NAME,value="password")
password.send_keys("bffffff8")

signup=driver.find_element(By.ID,value="loginBtn")
signup.click()