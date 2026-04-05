from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By

options = webdriver.EdgeOptions()
options.add_argument('--disabled-notification')


#here we can start edge v=browser as service
service_edge = Service("C:\Python37\Scripts\msedgedriver.exe")
driver = webdriver.Edge(service=service_edge, options=options)
driver.get("https://whatmylocation.com/")
driver.maximize_window()



