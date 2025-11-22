def p_error():
    button = driver.find_element(By.ID, "details-button")
    button.click()

    link = driver.find_element(By.ID, "proceed-link")
    link.click()

def details():
    elem = driver.find_element(By.NAME, "username")
    elem.clear()
    elem.send_keys("admin")

    elem = driver.find_element(By.NAME, "password")
    elem.clear()
    elem.send_keys("200C86919720")
    #elem.send_keys(Keys.RETURN)

    elem = driver.find_element(By.ID, "captcha")
    elem.screenshot("captcha.png")

    pytesseract.pytesseract.tesseract_cmd = 'C:/Program Files/Tesseract-OCR/tesseract.exe'

    im = Image.open("captcha.png")

    text = pytesseract.image_to_string(im, lang = 'eng')

    time.sleep(4)

    elem = driver.find_element(By.NAME, "captchaTextBox")
    elem.clear()
    elem.send_keys(text)

    print(text)
    
    if driver.title != "BroadBand Device Webserver":
        ok = driver.find_element(By.NAME, "OK")
        ok.click()
        time.sleep(4)
        refresh = driver.find_element(By.ID, "refreshcap")
        refresh.click()
        details()

from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time
from PIL import Image
import pytesseract
from selenium.webdriver.support.ui import Select

driver = webdriver.Edge()


driver.get("https://192.168.1.1")

if driver.title == "Privacy error":
    p_error()

details()

print("Logged In Successfully!!")

