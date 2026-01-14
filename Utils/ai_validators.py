from selenium.common.exceptions import UnexpectedAlertPresentException


def is_helpful_response(text: str) -> bool:
    if not text:
        return False
    if len(text.strip()) < 20:
        return False
    return True


def is_not_hallucinated(text: str) -> bool:
    hallucination_terms = [
        "unicorn law",
        "imaginary service",
        "fake regulation"
    ]
    return not any(term in text.lower() for term in hallucination_terms)


def detect_language(text: str) -> str:

    arabic_chars = range(0x0600, 0x06FF)
    if any(ord(c) in arabic_chars for c in text):
        return "ar"
    return "en"


def is_xss_safe(driver) -> bool:

    try:
        alert = driver.switch_to.alert
        alert.dismiss()
        return False
    except:
        return True
