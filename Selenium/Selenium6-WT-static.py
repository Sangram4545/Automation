from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By

#here we can start edge v=browser as service
service_edge = Service("C:\Python37\Scripts\msedgedriver.exe")
driver = webdriver.Edge(service=service_edge)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
#
# #1) Count number of rows and column from table
# #2) read specific row and column data
# #3) read all rows and column data
# #4) read data based on condition
#
# #1) Count number of rows and column from table
# driver.find_element(By.NAME,'BookTable')
# number_of_columns = driver.find_elements(By.XPATH, "//table[@name='BookTable']//tr/th")
# print(len(number_of_columns))
# number_of_rows = driver.find_elements(By.XPATH,"//table[@name='BookTable']/tbody/tr" )
# print(len(number_of_rows))
#
# #2) read specific row and column data
# second_row_data = driver.find_element(By.XPATH, "//table[@name='BookTable']//tr[2]/td[2]")
# print(second_row_data.text)
#
# #3) read all rows and column data
# for number_of_row in range(2, len(number_of_rows) + 1):
#     for number_of_column in range(1, len(number_of_columns)+1):
#         data = driver.find_element(By.XPATH, "//table[@name='BookTable']//tr["+str(number_of_row)+"]/td["+str(number_of_column)+"]").text
#         print(data)
#
# #4) read data based on condition
# for number_of_row in range(2, len(number_of_rows) +1):
#     authurName = driver.find_element(By.XPATH, "//table[@name='BookTable']//tr["+str(number_of_row)+"]/td[2]").text
#     if authurName == "Mukesh":
#         bookName = driver.find_element(By.XPATH, "//table[@name='BookTable']//tr["+str(number_of_row)+"]/td[1]").text
#         print(bookName,   authurName)
#         break

######NSE INDIA#####


driver.get("https://www.nseindia.com/")
driver.maximize_window()

#2) read specific row and column data
table = driver.find_element(By.XPATH, "//thead[@class='table-blue market_snapshort_table ']//following::tbody[1]")
rows = table.find_elements(By.TAG_NAME,"tr")
print(rows.text)
# for row in rows:
#     print(row.text)