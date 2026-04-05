import time

from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.edge.service import Service #for selenium4
from selenium.webdriver.common.by import By

options = webdriver.EdgeOptions()
options.add_argument('--disabled-notification')

#here we can start edge v=browser as service
service_edge = Service("C:\Python37\Scripts\msedgedriver.exe")
driver = webdriver.Edge(service=service_edge, options=options)
driver.get("https://textcompare.io/")
driver.maximize_window()
time.sleep(5)

input1 = driver.find_element(By.XPATH, "//textarea[@id='inputTextArea1']")
input2 = driver.find_element(By.XPATH, "//textarea[@id='inputTextArea2']")

input1.send_keys("hi Sangram")
act = ActionChains(driver)

#this is copy form input 1
#this action will perform select all
# act.key_down(Keys.CONTROL)
# act.send_keys('a')
# act.key_up(Keys.CONTROL)
# act.perform()
#select All operation
act.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()

#this action will perform Copy All
act.key_down(Keys.CONTROL).send_keys('c').key_up(Keys.CONTROL).perform()

#press tab key to navigate input2

# act.send_keys(Keys.TAB)
# act.perform()
time.sleep(5)
act.send_keys(Keys.TAB).perform()
time.sleep(5)
#we are shifting our control to input box 2

#perform paste option
act.key_down(Keys.CONTROL).send_keys('v').key_up(Keys.CONTROL).perform()

time.sleep(5)

