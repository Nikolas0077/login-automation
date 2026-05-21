# =========================================
# GHERKIN SYNTAX
# =========================================

# Feature: Login Page Automation Test

# Scenario 1: Username benar dan password benar
# Given user membuka halaman login
# When user memasukkan username dan password yang benar
# Then user berhasil login

# Scenario 2: Username benar dan password salah
# Given user membuka halaman login
# When user memasukkan username benar dan password salah
# Then user melihat pesan error


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time


# =========================================
# FUNCTION BUKA BROWSER
# =========================================

def buka_browser():

    options = Options()

    options.add_argument("--incognito")

    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    }

    options.add_experimental_option("prefs", prefs)

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.maximize_window()

    return driver


# =========================================
# TEST CASE 1
# =========================================

print("MEMULAI TEST CASE 1")

driver1 = buka_browser()

driver1.get("https://the-internet.herokuapp.com/login")

time.sleep(2)

driver1.find_element(By.ID, "username").send_keys("tomsmith")

driver1.find_element(By.ID, "password").send_keys("SuperSecretPassword!")

driver1.find_element(
    By.CSS_SELECTOR,
    "button[type='submit']"
).click()

time.sleep(2)

success_message = driver1.find_element(By.ID, "flash").text

if "You logged into a secure area!" in success_message:
    print("TEST CASE 1 PASSED")
else:
    print("TEST CASE 1 FAILED")

time.sleep(3)

driver1.quit()


# =========================================
# TEST CASE 2
# =========================================

print("MEMULAI TEST CASE 2")

driver2 = buka_browser()

driver2.get("https://the-internet.herokuapp.com/login")

time.sleep(2)

driver2.find_element(By.ID, "username").send_keys("tomsmith")

driver2.find_element(By.ID, "password").send_keys("passwordSalah")

driver2.find_element(
    By.CSS_SELECTOR,
    "button[type='submit']"
).click()

time.sleep(2)

error_message = driver2.find_element(By.ID, "flash").text

if "Your password is invalid!" in error_message:
    print("TEST CASE 2 PASSED")
else:
    print("TEST CASE 2 FAILED")

time.sleep(5)

driver2.quit()

print("SEMUA TEST SELESAI")