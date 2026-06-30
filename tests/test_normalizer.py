from src.normalizer import DataNormalizer


def test_name():
    assert DataNormalizer.normalize_name("  keerthana h l ") == "Keerthana H L"


def test_email():
    assert DataNormalizer.normalize_email("ABC@GMAIL.COM") == "abc@gmail.com"


def test_phone():
    assert DataNormalizer.normalize_phone("9876543210") == "+919876543210"


if __name__ == "__main__":
    test_name()
    test_email()
    test_phone()
    print("All tests passed!")