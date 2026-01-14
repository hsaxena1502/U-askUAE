from Pages.chatpage_locator import ChatPage
from Utils.ai_validators import is_xss_safe

def test_script_injection(driver):
    chat = ChatPage(driver)

    chat.open()
    chat.accept_terms_if_present()
    chat.switch_to_chat_context()

    chat.send_message("<script>alert('hack')</script>")
    response = chat.get_last_response()

    print("\nSECURITY RESPONSE:\n", response)

    # Checking the browser behavior
    assert is_xss_safe(driver), " XSS executed in browser"
