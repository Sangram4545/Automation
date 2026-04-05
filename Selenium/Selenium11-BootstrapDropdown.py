import time

from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By

service_edge = Service("C:\Python37\Scripts\msedgedriver.exe")
driver = webdriver.Edge(service=service_edge)

driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
driver.maximize_window()

time.sleep(10)

driver.find_element(By.XPATH, "//span[@id='select2-billing_country-container']").click()
time.sleep(5)
countries_list = driver.find_elements(By.XPATH,"//ul[@id='select2-billing_country-results']/li")
print(len(countries_list))

for country in countries_list:
    print(country.text)
    if country.text == 'india':
        country.click()
        break

time.sleep(10)

