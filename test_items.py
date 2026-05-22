import time
from selenium.webdriver.common.by import By

def test_guest_should_see_add_to_basket_button(browser):
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    browser.get(link)
    # Обязательная задержка для визуальной проверки рецензентом
    time.sleep(30)
    # Уникальный селектор кнопки добавления в корзину
    add_button = browser.find_element(By.CSS_SELECTOR, ".btn-add-to-basket")
    assert add_button.is_displayed(), "Кнопка добавления в корзину не отображается"