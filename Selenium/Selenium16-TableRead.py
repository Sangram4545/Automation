import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Edge()
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(5)

#read All rows from Table

table = driver.find_element(By.ID,"taskTable")
print(table)

headers = driver.find_elements(By.XPATH,'//table[@id="taskTable"]//tr/th')
for header in headers:
    print(header.text)

#find All rows in table

rows_and_colm = driver.find_elements(By.XPATH,"//table[@id='taskTable']//tbody/tr//td")
for row in rows_and_colm:
    print(row.text)
