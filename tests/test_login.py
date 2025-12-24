"""Unit Tests for Login Module"""
import sys
sys.path.insert(0, '..')
from src.auth.login import login, logout, validate_user, User

def test_login_success():
    result = login("testuser", "password123")
    assert result == True
    print("test_login_success passed")

def test_login_empty_username():
    result = login("", "password123")
    assert result == False
    print("test_login_empty_username passed")

def test_validate_user_short():
    valid, msg = validate_user("ab")
    assert valid == False
    print("test_validate_user_short passed")

def test_validate_user_valid():
    valid, msg = validate_user("testuser")
    assert valid == True
    print("test_validate_user_valid passed")

if __name__ == "__main__":
    test_login_success()
    test_login_empty_username()
    test_validate_user_short()
    test_validate_user_valid()
    print("\nAll login tests passed!")
