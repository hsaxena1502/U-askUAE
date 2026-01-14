from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from langdetect import detect, LangDetectException

class ChatPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    #       Locators
    ACCEPT_BUTTON = (By.XPATH, "//button[contains(text(),'Accept') or contains(text(),'Agree')]")
    CHAT_IFRAME = (By.XPATH, "//iframe")
    INPUT_BOX = (By.XPATH, "//*[@placeholder='Please ask me a question']")
    BOT_MESSAGES = (By.XPATH, "//div[normalize-space(text()) and not(ancestor::button)]")
    MESSAGES = (By.CLASS_NAME, "message")
    ARABIC_CHARS = "ابتثجحخدذرزسشصضطظعغفقكلمنهوي"



    def open(self):
        self.driver.get("https://askdls.u.ae/en/")

    def accept_terms_if_present(self):
        try:
            self.wait.until(lambda d: d.find_element(*self.ACCEPT_BUTTON)).click()
        except TimeoutException:
            pass

    def switch_to_chat_context(self):
        self.driver.switch_to.default_content()

        inputs = self.driver.find_elements(
            By.XPATH, "//div[@contenteditable='true' and contains(@class,'ask-input')]"
        )
        if inputs:
            return

        iframes = self.driver.find_elements(By.TAG_NAME, "iframe")
        for iframe in iframes:
            try:
                self.driver.switch_to.frame(iframe)
                inputs = self.driver.find_elements(
                    By.XPATH, "//div[@contenteditable='true']"
                )
                if inputs:
                    return
                self.driver.switch_to.default_content()
            except:
                self.driver.switch_to.default_content()

        raise AssertionError("Chat input not found in DOM or iframes")



    def send_message(self, text):
        input_box = self.wait.until(
            lambda d: d.find_element(
                By.XPATH,
                "//div[@contenteditable='true' and contains(@class,'ask-input')]"
            )
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", input_box
        )
        self.driver.execute_script("arguments[0].focus();", input_box)

        input_box.send_keys(text)
        input_box.send_keys(Keys.ENTER)




    def get_last_response(self, timeout=30):

        messages_before = self.driver.find_elements(*self.MESSAGES)
        old_count = len(messages_before)
        last_text_before = messages_before[-1].text if old_count > 0 else ""

        def response_arrived(driver):
            messages = driver.find_elements(*self.MESSAGES)

            # Case 1: New message added
            if len(messages) > old_count:
                return True

            # Case 2: Message updated (re-render scenario)
            if messages and messages[-1].text != last_text_before:
                return True

            return False

        try:
            WebDriverWait(self.driver, timeout).until(response_arrived)
        except TimeoutException:
            raise AssertionError(" Bot response did not appear or update")

        messages = self.driver.find_elements(*self.MESSAGES)
        return messages[-1].text.strip()





    def detect_language(text: str) -> str:

        try:
            return detect(text)
        except LangDetectException:
            return "unknown"