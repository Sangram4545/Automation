import time

from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By

service_edge = Service("C:\Python37\Scripts\msedgedriver.exe")
driver = webdriver.Edge(service=service_edge)

driver.get("https://jqueryui.com/datepicker/")
driver.maximize_window()

date = "5"
month = "October"
year = "1992"

driver.switch_to.frame(0)
driver.find_element(By.XPATH, "//input[@id='datepicker']").click()
time.sleep(5)


while True:
    mon = driver.find_element(By.XPATH,"//span[@class='ui-datepicker-month']").text
    yr = driver.find_element(By.XPATH, "//span[@class='ui-datepicker-year']").text
    if mon == month and yr == year:
        break
    else:
        # driver.find_element(By.XPATH, "//*[@id='ui-datepicker-div']/div/a[2]/span").click() #next
        driver.find_element(By.XPATH,"//*[@id='ui-datepicker-div']/div/a[1]/span").click()  #previous


#select date
date_ele= driver.find_elements(By.XPATH,"//table[@class='ui-datepicker-calendar']/tbody/tr/td/a")

for dt in date_ele:
    if dt.text==date:
        dt.click()
        time.sleep(5)
        break



