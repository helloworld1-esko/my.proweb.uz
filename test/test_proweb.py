import time
from time import sleep

from pages.auth_page import AuthPage
from pages.home_page import HomePage
from pages.homework_page import HomeWorkPage
def test_auth_chrome(driver_chrome):
    driver_chrome.get("https://my.proweb.uz/log-in?q=/home")
    auth_page = AuthPage(driver_chrome)
    auth_page.enter_phone_number("998905821077")
    time.sleep(3)
    auth_page.click_btn_login()
    auth_page.enter_password("Roma_2010")
    time.sleep(3)
    auth_page.click_btn_password()
    time.sleep(3)
    try:
        auth_page.click_btn_session()
        time.sleep(3)
        auth_page.click_btn_finish()
        time.sleep(3)
    except:
        pass

    group_card =


    home_page = HomePage(driver_chrome)
    home_page.click_vid_inst()
    time.sleep(3)
    home_page.click_btn_fullscreen()
    time.sleep(10)
    home_page.click_pause()

    home_page.click_btn_minimize()
    time.sleep(3)


    home_page.click_avatar()
    time.sleep(3)
    home_page.click_btn_exit()
    time.sleep(3)
    home_page.click_exit_confirm()

