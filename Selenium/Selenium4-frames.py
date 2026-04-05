import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()

driver.get("https://testpages.herokuapp.com/styled/alerts/alert-test.html")
time.sleep(10)
driver.maximize_window()

#open any page which having frames
#switch to frame1
driver.switch_to.frame('frame1')
#click on partial link
driver.find_element(By.LINK_TEXT,'abc.com')
#retrun to main page *** compulsary or else wtich frame will not work
driver.switch_to.default_content()

#switch to frame2
driver.switch_to.frame('frame2')
#click on partial link
driver.find_element(By.LINK_TEXT,'pqa.com')
#retrun to main page *** compulsary or else wtich frame will not work
driver.switch_to.default_content()


#selnium 4
# driver.switch_to(frame by name, frame by id, frame by webelement, frame by index(0,1,2))
#but selecting multiple frame we need to retrun back to main frame window by
# driver.switch_to.default_content()


