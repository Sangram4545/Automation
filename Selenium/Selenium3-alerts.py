import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Edge()

driver.get("https://testpages.herokuapp.com/styled/alerts/alert-test.html")
time.sleep(5)
driver.maximize_window()

driver.find_element(By.XPATH,"//input[@id='confirmexample']").click()
time.sleep(5)

#to handle to Alert
alert_window = driver.switch_to.alert
print(alert_window)
alert_window.accept()

