import time

from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

service_edge = Service("C:\Python37\Scripts\msedgedriver.exe")
driver = webdriver.Edge(service=service_edge)

driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
driver.maximize_window()

#open date picker
driver.find_element(By.XPATH, "//input[@id='dob']").click()
#date picker month
date_picker_month = Select(driver.find_element(By.XPATH,"//select[@class='ui-datepicker-month']"))
date_picker_month.select_by_visible_text("Oct")

#select year
year_picker = Select(driver.find_element(By.XPATH,"//select[@class='ui-datepicker-year']"))
year_picker.select_by_value("1992")

#each and Every date:
all_date = driver.find_elements(By.XPATH, "//table[@class='ui-datepicker-calendar']/tbody/tr/td/a")

for dt in all_date:
    if dt.text == "5":
        dt.click()
        break
