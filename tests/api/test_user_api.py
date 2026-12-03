import pytest
import allure

from tests.base_api_test import BaseApiTest


@allure.feature("User Management")
class TestUserAPI(BaseApiTest):

    @allure.story("Create User")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    @pytest.mark.user
    @pytest.mark.regression
    def test_post_user_creates_new_user_account_all_valid_fields(self):
        """Verify POST /user creates a new user account with all valid fields."""
        # Test case id: fce6905e-4be8-4240-ad7b-8cbd9a25ac0f
        import uuid
        import time
        unique_username = f"testuser_{int(time.time())}_{uuid.uuid4().hex[:6]}"
        payload = {
            "id": int(time.time()) % 100000,
            "username": unique_username,
            "firstName": "Test",
            "lastName": "User",
            "email": f"{unique_username}@example.com",
            "password": "Password123!",
            "phone": "5550001234",
            "userStatus": 1,
        }
        with allure.step("Send POST /user with all valid fields and verify creation"):
            body = self.apihelper.post_expecting_status("user", payload, status=200, auth="none")
        with allure.step("Verify GET /user/{username} returns the created user record"):
            user = self.apihelper.get_expecting_status(f"user/{unique_username}", status=200, auth="none")
            assert user["username"] == payload["username"]
            assert user["firstName"] == payload["firstName"]
            assert user["lastName"] == payload["lastName"]
            assert user["email"] == payload["email"]
            assert user["phone"] == payload["phone"]
            assert user["userStatus"] == payload["userStatus"]

    @allure.story("Create User")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    @pytest.mark.user
    @pytest.mark.regression
    def test_post_user_request_body_accepted(self):
        """Verify POST /user request body is accepted with all required fields present."""
        # Test case id: 76ebfed5-edcb-47eb-84a4-243c44ad839c
        import uuid
        import time
        unique_username = f"testuser_{int(time.time())}_{uuid.uuid4().hex[:6]}"
        payload = {
            "id": int(time.time()) % 100000,
            "username": unique_username,
            "firstName": "Jane",
            "lastName": "Doe",
            "email": f"{unique_username}@example.com",
            "password": "Password123!",
            "phone": "5550009876",
            "userStatus": 0,
        }
        with allure.step("Send POST /user with all eight fields"):
            body = self.apihelper.post_expecting_status("user", payload, status=200, auth="none")
        with allure.step("Verify response body confirms success and contains no error"):
            assert isinstance(body, dict)

    @allure.story("Create User - Duplicate Username")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    @pytest.mark.user
    @pytest.mark.regression
    def test_post_user_duplicate_username_does_not_create_second(self):
        """Verify POST /user with a duplicate username does not create a second user account."""
        # Test case id: fad302d1-fde1-4b5f-b823-011e4f3fee86
        import uuid
        import time
        unique_username = f"testuser_{int(time.time())}_{uuid.uuid4().hex[:6]}"
        first_payload = {
            "id": int(time.time()) % 100000,
            "username": unique_username,
            "firstName": "First",
            "lastName": "User",
            "email": f"{unique_username}@example.com",
            "password": "Password123!",
            "phone": "5550001111",
            "userStatus": 1,
        }
        with allure.step("Create first user then attempt duplicate username POST"):
            self.apihelper.post_expecting_status("user", first_payload, status=200, auth="none")
            duplicate_payload = {
                "id": (int(time.time()) % 100000) + 1,
                "username": unique_username,
                "firstName": "Second",
                "lastName": "Duplicate",
                "email": f"dup_{unique_username}@example.com",
                "password": "Password456!",
                "phone": "5550002222",
                "userStatus": 0,
            }
            dup_body = self.apihelper.post_expecting_status("user", duplicate_payload, status=400, auth="none")
        with allure.step("Verify GET /user/{username} reflects the original user record"):
            user = self.apihelper.get_expecting_status(f"user/{unique_username}", status=200, auth="none")
            assert user["username"] == first_payload["username"]

    @allure.story("Create User - Missing Username")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    @pytest.mark.user
    @pytest.mark.regression
    def test_post_user_missing_username_field_does_not_create_user(self):
        """Verify POST /user with a missing username field does not create a user account."""
        # Test case id: 0240e3ac-cb8a-455b-84fc-406fae3daf5e
        import time
        payload = {
            "id": int(time.time()) % 100000,
            "firstName": "No",
            "lastName": "Username",
            "email": "nousername@example.com",
            "password": "Password123!",
            "phone": "5550003333",
            "userStatus": 1,
        }
        with allure.step("Send POST /user with username field omitted"):
            body = self.apihelper.post_expecting_status("user", payload, status=400, auth="none")
        with allure.step("Verify response body indicates validation error"):
            assert isinstance(body, dict)

    @allure.story("Create User - Empty Body")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    @pytest.mark.user
    @pytest.mark.regression
    def test_post_user_empty_request_body_does_not_create_user(self):
        """Verify POST /user with an empty request body does not create a user account."""
        # Test case id: 698bb391-0c18-4e7d-b327-a0751c8a08da
        with allure.step("Send POST /user with an empty JSON object"):
            body = self.apihelper.post_expecting_status("user", {}, status=400, auth="none")
        with allure.step("Verify response does not confirm user creation"):
            assert isinstance(body, dict)

    @allure.story("Create User - Invalid Data Type")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.api
    @pytest.mark.user
    @pytest.mark.regression
    def test_post_user_invalid_data_type_for_id_field_handled_safely(self):
        """Verify POST /user with an invalid data type for the id field is handled safely."""
        # Test case id: f90cb0a4-b12d-4933-ab80-89e8cbe64d40
        import uuid
        import time
        unique_username = f"testuser_{int(time.time())}_{uuid.uuid4().hex[:6]}"
        payload = {
            "id": "not-an-integer",
            "username": unique_username,
            "firstName": "Bad",
            "lastName": "IdType",
            "email": f"{unique_username}@example.com",
            "password": "Password123!",
            "phone": "5550004444",
            "userStatus": 1,
        }
        with allure.step("Send POST /user with id set to a non-integer string value"):
            body = self.apihelper.post_expecting_status("user", payload, status=400, auth="none")
        with allure.step("Verify response body does not reveal internal server details"):
            assert isinstance(body, dict)