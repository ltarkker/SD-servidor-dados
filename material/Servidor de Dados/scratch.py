from selenium import webdriver
from time import sleep

navegador = webdriver.Chrome()

navegador.get('https://emp3juice.la/')


navegador.find_element_by_xpath('//*[@id="1"]').click()

sleep(3)

navegador.quit()
