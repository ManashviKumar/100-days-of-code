from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# -------------------- #
# SETUP
# -------------------- #
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://appbrewery.github.io/gym/")

wait = WebDriverWait(driver, 10)

# -------------------- #
# LOGIN
# -------------------- #
driver.find_element(By.ID, "login-button").click()

driver.find_element(By.ID, "email-input").send_keys("student@test.com")
driver.find_element(By.ID, "password-input").send_keys("password123")
driver.find_element(By.ID, "submit-button").click()

wait.until(
    EC.presence_of_element_located((By.TAG_NAME, "button"))
)

# -------------------- #
# BOOK CLASSES
# -------------------- #
classes_booked = 0
waitlists_joined = 0
already_booked = 0

expected_bookings = []
activity_log = []

booking_buttons = driver.find_elements(
    By.CSS_SELECTOR,
    "button[id^='book-button-']"
)

for button in booking_buttons:

    button_id = button.get_attribute("id").lower()

    # Tuesday 6PM classes
    is_tuesday = "1800" in button_id and "2026-10-20" in button_id

    # Thursday 6PM classes
    is_thursday = "1800" in button_id and "2026-10-22" in button_id

    if not (is_tuesday or is_thursday):
        continue

    class_name = button_id.replace("book-button-", "")
    status = button.text.strip()

    if status == "Book Class":
        button.click()
        classes_booked += 1
        expected_bookings.append(class_name)
        activity_log.append(f"BOOKED: {class_name}")

    elif status == "Join Waitlist":
        button.click()
        waitlists_joined += 1
        activity_log.append(f"WAITLIST: {class_name}")

    else:
        already_booked += 1
        expected_bookings.append(class_name)
        activity_log.append(f"ALREADY BOOKED: {class_name}")

# -------------------- #
# GO TO MY BOOKINGS
# -------------------- #
driver.find_element(By.ID, "my-bookings-button").click()

wait.until(
    EC.presence_of_element_located((By.TAG_NAME, "body"))
)

# -------------------- #
# VERIFY BOOKINGS
# -------------------- #
actual_bookings = []

booking_cards = driver.find_elements(
    By.CSS_SELECTOR,
    "[id*='booking'], [class*='booking']"
)

for card in booking_cards:
    text = card.text.lower()

    if (
        "6:00 pm" in text and
        ("tuesday" in text or "thursday" in text)
    ):
        actual_bookings.append(text)

# -------------------- #
# PRINT RESULTS
# -------------------- #
print("\n--- BOOKING ACTIONS ---")
for item in activity_log:
    print(item)

print("\n--- VERIFICATION RESULTS ---")
print(f"Expected Tuesday/Thursday 6PM bookings: {len(expected_bookings)}")
print(f"Actual Tuesday/Thursday 6PM bookings: {len(actual_bookings)}")

if len(expected_bookings) == len(actual_bookings):
    print("✅ VERIFICATION PASSED")
else:
    print("❌ VERIFICATION FAILED")

print("\nBooked Classes Found:")

for booking in actual_bookings:
    print("-", booking[:80])