import os
import time

from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By

service_edge = Service("C:\Python37\Scripts\msedgedriver.exe")
driver = webdriver.Edge(service=service_edge)

driver.get("https://demo.nopcommerce.com/")
driver.maximize_window()
time.sleep(10)

# #1) when we want to save ss at specific folder
# driver.save_screenshot(os.getcwd() + "homepage.png")

#2) it will save screen shot at current directory
driver.get_screenshot_as_file('homepage_ss.png')
time.sleep(5)
driver.close()