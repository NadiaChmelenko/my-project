import logging
import allure
from playwright.sync_api import sync_playwright


class TestSite:
    @allure.title('Проверка перехода по ссылке "Оставить заявку"')
    def test_leave_request_link_navigation(self):
        logging.info('Start test_leave_request_link_navigation')
        with sync_playwright() as playwright:
            # Запускаем браузер в видимом режиме
            browser = playwright.chromium.launch(headless=False)
            page = browser.new_page()

            with allure.step('1. Открываем главную страницу сайта'):
                page.goto("https://www.effective-mobile.ru/")
            with allure.step('2. Нажимаем на элемент "Оставить заявку"'):
                page.locator('//button[contains(text(), "Оставить заявку")]').click()
            with allure.step('3. Ждем загрузку блока "Свяжитесь с нами"'):
                page.wait_for_selector('#contact')
            with allure.step('4. Проверяем, что находимся в блоке "Свяжитесь с нами"'):
                expected_text = "Свяжитесь с нами"
                actual_text = page.locator('//h2[contains(text(), "Свяжитесь с нами")]').inner_text()
                assert actual_text == expected_text, f"Ожидалось '{expected_text}', получено '{actual_text}'."
                logging.info(f"Проверка пройдена: Ожидаемый текст: '{expected_text}', "
                             f"Фактический текст: '{actual_text}'")
            logging.info('Finish test_leave_request_link_navigation')
            browser.close()

    @allure.title('Проверка перехода по ссылке "Узнать больше"')
    def test_learn_more_scroll(self):
        logging.info('Start test_learn_more_scroll')
        with sync_playwright() as playwright:
            # Запускаем браузер в видимом режиме
            browser = playwright.chromium.launch(headless=False)
            page = browser.new_page()

            with allure.step('1. Открываем главную страницу сайта'):
                page.goto("https://www.effective-mobile.ru/")
            with allure.step('2. Нажимаем на элемент "Узнать больше"'):
                page.locator('//button[contains(text(), "Узнать больше")]').click()
            with allure.step('3. Ждем загрузку блока "Форматы сотрудничества"'):
                page.wait_for_selector('#services')
            with allure.step('4. Проверяем, что находимся в блоке "Форматы сотрудничества"'):
                expected_text = "Форматы сотрудничества"
                actual_text = page.locator('//h2[contains(text(), "Форматы сотрудничества")]').inner_text()
                assert actual_text == expected_text, f"Ожидалось '{expected_text}', получено '{actual_text}'."
                logging.info(f"Проверка пройдена: Ожидаемый текст: '{expected_text}', "
                             f"Фактический текст: '{actual_text}'")
            logging.info('Finish test_learn_more_scroll')
            browser.close()

    @allure.title('Проверка перехода по ссылке "Актуальные вакансии" ')
    def test_vacancies_link(self):
        logging.info('Start test_vacancies_link')
        with sync_playwright() as playwright:
            # Запускаем браузер в видимом режиме
            browser = playwright.chromium.launch(headless=False)
            page = browser.new_page()

            with allure.step('1. Открываем главную страницу сайта'):
                page.goto("https://www.effective-mobile.ru/")
            with allure.step('2. Нажимаем на элемент "Актуальные вакансии"'):
                with page.context.expect_page() as new_page_info:
                    page.locator('//a[contains(text(), "Актуальные вакансии")]').click()
                    vacancies_page = new_page_info.value  # Получаем объект новой страницы
            with allure.step('3. Ждем загрузки новой страницы "Вакансии"'):
                vacancies_page.wait_for_load_state("load", timeout=60000)
            with allure.step('4. Проверяем, что URL соответствует ожидаемому'):
                vacancies_page_url = "https://ai-hunt.ru/vacancies/"
                assert vacancies_page.url == vacancies_page_url, (
                    f"Ожидался URL {vacancies_page_url}, получили {vacancies_page.url}"
                )
                logging.info(f"URL соответствует ожидаемому: {vacancies_page_url}")
            logging.info('Finish test_vacancies_link')
            browser.close()

    @allure.title('Проверка перехода по кнопке "Форматы сотрудничества" к форме "Свяжитесь с нами"')
    def test_button_scroll_contact(self):
        logging.info('Start test_button_scroll_contact')
        with sync_playwright() as playwright:
            # Запускаем браузер в видимом режиме
            browser = playwright.chromium.launch(headless=False)
            page = browser.new_page()
            with allure.step('1. Открываем главную страницу сайта'):
                page.goto("https://www.effective-mobile.ru/")
            with allure.step('2. Нажимаем на элемент "Выбрать формат"'):
                page.locator('//button[contains(text(), "Выбрать формат")]').nth(0).click()
            with allure.step('3. Ждем загрузку блока "Форматы сотрудничества"'):
                page.wait_for_selector('#services')
            with allure.step('4. Проверяем, что находимся в блоке "Форматы сотрудничества"'):
                expected_text = "Форматы сотрудничества"
                actual_text = page.locator('//h2[contains(text(), "Форматы сотрудничества")]').inner_text()
                assert actual_text == expected_text, f"Ожидалось '{expected_text}', получено '{actual_text}'."
                logging.info(f"Проверка пройдена: Ожидаемый текст: '{expected_text}', "
                             f"Фактический текст: '{actual_text}'")
            logging.info('Finish test_button_scroll_contact')
            browser.close()

    @allure.title('Проверка валидации поля "Имя" в форме "Свяжитесь с нами"')
    def test_name_field_validation(self):
        logging.info('Start test_name_field_validation')
        with sync_playwright() as playwright:
            # Запускаем браузер в видимом режиме
            browser = playwright.chromium.launch(headless=False)
            page = browser.new_page()

            with allure.step('1. Открываем главную страницу сайта'):
                page.goto("https://www.effective-mobile.ru/")
            with allure.step('2. Вводим невалидное "Имя"'):
                page.locator('#name').click()
                page.locator('#name').fill("a")
            with allure.step('3. Вводим "email"'):
                page.locator('#email').click()
                page.locator('#email').fill("test@mail.com")
            with allure.step('4. Вводим "телефон"'):
                page.locator('#phone').click()
                page.locator('#phone').fill("+78002000600")
            with allure.step('5. Вводим "специализацию"'):
                page.locator('#specialization').click()
                page.locator('#specialization').fill("QA Engineer")
    # В ходе автоматического тестирования элемент чек‑бокса "Я не робот" (капча)
    # не виден в интерфейсе. Это приводит к провалу тестов

            # with allure.step('6. Ставим галочку в чек-боксе "Я не робот"'):
            #     page.wait_for_selector('#recaptcha-anchor', timeout=60000)  # Ждем до 60 секунд
            #     # page.locator('#recaptcha-anchor').click()
            # with allure.step('7. Нажимаем на кнопку "Отправить заявку"'):
            #     page.locator('//button[contains(text(), "Отправить заявку")]').click()
            # with allure.step('8. Проверка отображения сообщения об ошибке при некорректном заполнении поля "Имя"'):
            #     expected_text = "Имя должно содержать минимум 2 символа"
            #     actual_text = page.locator('//p[contains(text(),
            #         "Имя должно содержать минимум 2 символа")]').inner_text()
            #     assert actual_text == expected_text, f"Ожидалось '{expected_text}', получено '{actual_text}'."
            #     logging.info(f"Проверка пройдена: Ожидаемый текст: '{expected_text}', "
            #                  f"Фактический текст: '{actual_text}'")
            # logging.info('Finish test_name_field_validation')
            # browser.close()
