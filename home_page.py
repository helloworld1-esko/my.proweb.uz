from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

class HomeWorkPage:
    def __init__(self):

        self.home_work = (By.CSS_SELECTOR,"#tabbar > div > div.tab-header > div.tab-header__wrapper > div:nth-child(4)")
        self.check_hm = (By.CSS_SELECTOR,"#app > div > div.container.container_mobile > div > div > div.tab-content.group-homeworks-tab-content > div > div > div > div:nth-child(2) > div.work-dropdown.homework-card_drop.grow > div > div")
        self.btn_task = (By.CSS_SELECTOR, "#app > div > div.container.container_mobile > div > div > div.tab-content.group-homeworks-tab-content > div > div > div > div:nth-child(2) > div.work-dropdown.homework-card_drop.grow.homework-card_drop-active > div.work-dropdown-content > div > button")
        self.enter_comment_input = (By.CSS_SELECTOR,"#app > div > div.container.homework-page-container > div > div > div > div.solved-homework__materials > div.message-input.relative.solved-homework-input > div > div > label > textarea")
        self.input_com = (By.CSS_SELECTOR,"#app > div > div.container.homework-page-container > div > div > div > div.solved-homework__materials > div.message-input.relative.solved-homework-input > button")


    def home_work(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable((self.home_work))).click()

    def check_hm(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable((self.check_hm))).click()

    def btn_task(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable((self.btn_task))).click()

    def enter_comment_input(self, comment_input):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.presence_of_element_located(self.enter_comment_input)).send_keys(comment_input)

    def input_com(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable((self.input_com))).click()