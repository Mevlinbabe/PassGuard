import passguard


def test_weak_password():
    assert passguard.get_strength(passguard.calculate_score("abc123")) == "Weak"

def test_strong_password():
    assert passguard.get_strength(passguard.calculate_score("RiverStone@Secure")) == "Strong"

def test_common_password_detection():
    assert passguard.is_common_password("Password2024!") == True

def test_year_pattern_detection():
    assert passguard.has_year_pattern("Password2024!") == True

def test_keyboard_sequence_detection():
    assert passguard.has_keyboard_sequence("qwerty123") == True

def test_repeated_characters_detection():
    assert passguard.has_repeated_characters("Helllo123!") == True

def test_entropy_calculation():
    assert passguard.calculate_entropy("Abc123!") > 0

def test_password_without_year():
    assert passguard.has_year_pattern("RiverStoneSecure!") == False

def test_medium_password():
    assert passguard.get_strength(passguard.calculate_score("Abcdef12")) == "Medium"