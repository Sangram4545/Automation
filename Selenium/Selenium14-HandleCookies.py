import time

from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By

service_edge = Service("C:\Python37\Scripts\msedgedriver.exe")
driver = webdriver.Edge(service=service_edge)

driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
driver.maximize_window()

time.sleep(10)

# #print details of all cookies
# for cookie in current_cookies:
#     print(cookie.get('name'),':',cookie.get('value'))


#add new cookie to browser
driver.add_cookie({'name':'my_cookie1', 'value':'123345'})
current_cookies = driver.get_cookies()
print('Size of cookie before deleted one:', len(current_cookies))


#delete specific cookie form browser
driver.delete_cookie('my_cookie1')
cookies = driver.get_cookies()
print('Size of cookie after deleted one:', len(cookies))

#delete all cookies from browser
driver.delete_all_cookies()
cookies = driver.get_cookies()
print('Size of cookie after deleting all:', len(cookies))

