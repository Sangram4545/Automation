import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.edge.service import Service
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

options = webdriver.ChromeOptions()
options.add_argument('--disabled-notification')

# service_edge = Service("C:\Python37\Scripts\msedgedriver.exe")
service_chrome = Service("C:\Python37\Scripts\chromedriver.exe")
driver = webdriver.Chrome(service=service_chrome, options=options)

#Mouse Hover
# driver.get("https://testautomationpractice.blogspot.com/")
# time.sleep(10)
# driver.maximize_window()
#
# driver.find_element(By.XPATH,"//input[@name='username']").send_keys("Admin")
# driver.find_element(By.XPATH,"//input[@type='password']").send_keys("admin123")
# driver.find_element(By.XPATH,"//button[@type='submit']").click()
# time.sleep(10)
#
# #Mouse Hover operation
# admin = driver.find_element(By.XPATH,"//a[@href='/web/index.php/admin/viewAdminModule']")
# user_mgmt = driver.find_element(By.XPATH,"//span[contains(text(),'User Management')]")
# users = driver.find_element(By.XPATH, "//a[contains(text(),'Users')]]")
#
# act = ActionChains(driver)
# act.move_to_element(admin).move_to_element(user_mgmt).move_to_element(users).click().perform()


## Perform the Right Click Action
# driver.get("https://swisnl.github.io/jQuery-contextMenu/demo.html")
# driver.maximize_window()
# time.sleep(5)
# button = driver.find_element(By.XPATH, "//span[@class='context-menu-one btn btn-neutral']")
#
# act = ActionChains(driver)
# act.context_click(button).perform()
# time.sleep(5)


# #Double Click Action
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# time.sleep(5)
# field1 = driver.find_element(By.XPATH,"//input[@id='field1']")
# field1.clear()
# field1.send_keys('Welcome Double Click')
# time.sleep(5)
# button = driver.find_element(By.XPATH, "//button[@ondblclick='myFunction1()']")
# act = ActionChains(driver)
# act.double_click(button).perform()
# time.sleep(5)

# #Drag and Drop
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# time.sleep(5)
#
# source = driver.find_element(By.XPATH, "//div[@id='draggable']")
#
# target = driver.find_element(By.XPATH,"//div[@id='droppable']")
#
# act = ActionChains(driver)
# act.drag_and_drop(source,target).perform()
# time.sleep(10)

#--------------------------------------------
#Slider using Mouse
#---------------------------------------------
# driver.get("https://www.jqueryscript.net/demo/Price-Range-Slider-jQuery-UI/")
# driver.maximize_window()
# time.sleep(5)
#
# driver.find_element(By.ID,'slider-range')
#
# min_slider = driver.find_element(By.XPATH,'//*[@id="slider-range"]/span[1]')
# max_slider = driver.find_element(By.XPATH,'//*[@id="slider-range"]/span[2]')
#
# print('before sliding the locations')
# print(f'Min Slider Location {min_slider.location}')
# print(f'Max Slider location {max_slider.location}')
#
#
# act = ActionChains(driver)
# act.drag_and_drop_by_offset(min_slider,100,0).perform()
# act.drag_and_drop_by_offset(max_slider,-50,0).perform()
# print('After sliding the locations')
# print(f'Min Slider Location {min_slider.location}')
# print(f'Max Slider location {max_slider.location}')
# time.sleep(5)

#--------------------------------------------------
#Scrolling the Page
#----------------------------------------------------
#1)
driver.get("https://www.countries-ofthe-world.com/flags-of-the-world.html")
driver.maximize_window()
time.sleep(15)

# 1) Scroll down page by pixel
# driver.execute_script("window.scrollBy(0,3000)","")#these scripts needs to be memorized
# value = driver.execute_script("return window.pageYOffset;")
# print('number pixel of : ',value)
#
#2) Scroll down page till the element visible (ERROR for me JS script execution)
# flag = driver.find_element(By.XPATH, "//img[@alt='Flag of India']")
# driver.execute_script("argument[0].scrollIntoView();",flag)
# value = driver.execute_script("return window.pageYOffset;")
# print('number pixel of : ',value)
# time.sleep(10)

#3) Scroll down till page end
driver.execute_script("window.scrollBy(0,document.body.scrollHeight)","")
time.sleep(10)
value = driver.execute_script("return window.pageYOffset;")
print('number pixel of : ',value)


#4) Scroll up
driver.execute_script("window.scrollBy(0,-document.body.scrollHeight)","")
time.sleep(10)
value = driver.execute_script("return window.pageYOffset;")
print('number pixel of : ',value)