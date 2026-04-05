import os
import time

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By

service_edge = Service("C:\Python37\Scripts\msedgedriver.exe")
driver = webdriver.Edge(service=service_edge)

# driver.get("https://demo.nopcommerce.com/")
# driver.maximize_window()
# time.sleep(10)
#
# reg_link = Keys.CONTROL + Keys.ENTER
# driver.find_element(By.LINK_TEXT,'Register').send_keys(reg_link)
# time.sleep(10)

#NewTab in Selenium4 ==> open new tab and switch to new tab

# driver.get('https://www.opencart.com/')
# driver.switch_to.new_window('tab')  #open new window
# driver.get('https://www.orangehrm.com/')


driver.get('https://www.opencart.com/')
driver.switch_to.new_window('window')  #open new window
driver.get('https://www.orangehrm.com/')
