import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import os

location = os.getcwd()

def chrome_setup():
    service_chrome = Service('C:\Python37\Scripts\chromedriver.exe')

    #downlaod file in current directory code
    preference ={"download.default_directory":location}
    #to download pdf file need to add "plugins.always_open_pdf_externally:True""plugins.always_open_pdf_externally:True
    # preference ={"download.default_directory":location,"plugins.always_open_pdf_externally":True}
    ops = webdriver.ChromeOptions()
    ops.add_experimental_option('prefs',preference)

    driver = webdriver.Chrome(service=service_chrome, options=ops)
    return driver


#automation code to download file
driver = chrome_setup()
driver.get("https://file-examples.com/index.php/sample-documents-download/sample-doc-download/")
driver.maximize_window()
time.sleep(10)
driver.find_element(By.XPATH,"//tbody/tr[1]/td[5]/a[1]").click()
time.sleep(10)