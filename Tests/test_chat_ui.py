from Pages.chatpage_locator import ChatPage

def test_chat_input_and_clear(driver):
    chat = ChatPage(driver)

    chat.open()

    chat.accept_terms_if_present()

    chat.send_message("Hello")

