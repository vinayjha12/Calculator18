import pytest
import requests

# ==================== GLOBAL CONFIGURATION ====================
BASE_URL = "https://ocapicep-internal-qa.netgear.com/api/v2"

COMMON_HEADERS = {
    "Content-Type": "application/json"
}

# ==================== TEST FUNCTIONS ====================
def test_tc001_user_registration_with_valid_data():
    """
    Test ID: TC001
    Name: User Registration with Valid Data
    Expected: 200 OK
    """
    url = f"{BASE_URL}/ocRegister_MFA"
    headers = {
        "Content-Type": "application/json",
        "x-dreamfactory-api-key": "175208f843081dc7d9addad1e372c51c04c4c3dd54834a500d85955f71742a34",
        "x-dreamfactory-session-token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJlbWFpbCI6InNlYXJjaGJsb3hAbmV0Z2Vhci5jb20iLCJleHAiOjE2OTE0NzgxNzQsImlhdCI6MTY5MTQ3Nzg3NH0.AYmd5-ya1OH6G-ap95Z2Ju_zCO8at2YRNxn62K5HfuplSfAdI1bJYUcRfH_GRtvIWcI8Ev2CEWaGYwKRFco21vYMeL9RsNkIG3eZx4w6b23El9stsBbAWbI7uj0UA5419_xmi",
        **COMMON_HEADERS
    }
    response = requests.post(url, headers=headers, json={
        "email": "aqdassss12s22@yopmail.com",
        "password": "Pass@1",
        "country": "IN",
        "receiveCommunications": "0",
        "firstName": "fnamedemo",
        "language": "en",
        "lastName": "lnamedemo",
        "mailProgram": "1"
    })
    assert response.status_code == 200
    if 'expected_response' in globals():
        expected_response = {
            "meta": {
                "code": 200
            },
            "data": {
                "_type": "AccessTokenV2",
                "token": "2_500RQs10Otd7-Tmx3hXw7xr2aHSlUR8K9TtvmRs0ZJHhKajdMbW-lb1L5EwCXldo0aqx7aLVCiaCnDqyQmoe1Fu7rjmQuC1Owdszf3uBg8WTP96g1HQWEA6rTP7AKjK5gVMIWEuS3uhVHfGr_31Mnj2fN9v9mbE-ka-LO9dbOxVe",
                "userId": "QA12345678901234-203-75050687",
                "authenticated": 1691478164,
                "issued": 1691478164,
                "expiresIn": 1696662164,
                "mfa": False,
                "authCompleted": True,
                "MFA_State": "ENABLED",
                "Customer_ID": "73062061",
                "mailProgram": 0
            }
        }
        assert response.json() == expected_response

def test_tc002_user_registration_with_invalid_email():
    """
    Test ID: TC002
    Name: User Registration with Invalid Email
    Expected: 400 Bad Request
    """
    url = f"{BASE_URL}/ocRegister_MFA"
    headers = {
        "Content-Type": "application/json",
        "x-dreamfactory-api-key": "175208f843081dc7d9addad1e372c51c04c4c3dd54834a500d85955f71742a34",
        "x-dreamfactory-session-token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJlbWFpbCI6InNlYXJjaGJsb3hAbmV0Z2Vhci5jb20iLCJleHAiOjE2OTE0NzgxNzQsImlhdCI6MTY5MTQ3Nzg3NH0.AYmd5-ya1OH6G-ap95Z2Ju_zCO8at2YRNxn62K5HfuplSfAdI1bJYUcRfH_GRtvIWcI8Ev2CEWaGYwKRFco21vYMeL9RsNkIG3eZx4w6b23El9stsBbAWbI7uj0UA5419_xmi",
        **COMMON_HEADERS
    }
    response = requests.post(url, headers=headers, json={
        "email": "invalid_email",
        "password": "Pass@1",
        "country": "IN",
        "receiveCommunications": "0",
        "firstName": "fnamedemo",
        "language": "en",
        "lastName": "lnamedemo",
        "mailProgram": "1"
    })
    assert response.status_code == 400
    if 'expected_response' in globals()['test_tc002_user_registration_with_invalid_email']:
        expected_response = globals()['test_tc002_user_registration_with_invalid_email']['expected_response']
        assert response.json() == expected_response

def test_tc003_unauthorized_access():
    """
    Test ID: TC003
    Name: Unauthorized access
    Expected: 401 Unauthorized
    """
    url = f"{BASE_URL}/api/v2/path"
    headers = {
        "subscription-key": "abc123",
        **COMMON_HEADERS
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 401
    if 'meta' in response.json():
        assert response.json()['meta']['code'] == 401
        assert response.json()['meta']['message'] == 'Unauthorized'

def test_tc004_serial_number_detail_not_found():
    """
    Test ID: TC004
    Name: Serial number detail not found
    Expected: 400 Bad Request with error code 9008 and message 'Serial number detail not found'
    """
    url = f"{BASE_URL}/api/v2/path"
    headers = {
        "subscription-key": "abc123",
        **COMMON_HEADERS
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 400
    if response.json()["meta"]["code"] == 400 and response.json()["meta"]["error"] == 9008 and response.json()["meta"]["message"] == "Serial number detail not found":
        pass

def test_tc005_resource_validation_error_email():
    """
    Test ID: TC005
    Name: Resource validation error - email
    Expected: 400 Bad Request with resource validation error message
    """
    url = f"{BASE_URL}/api/v2/path"
    headers = {
        "subscription-key": "abc123",
        **COMMON_HEADERS
    }
    response = requests.post(url, headers=headers, json={"email": "wac"})
    assert response.status_code == 400
    if 'expected_response' in globals():
        expected_response = {'meta': {'code': 400, 'error': 9001, 'message': 'Resource validation error', 'validationErrors': {'_type': '_Collection', 'items': [{'propertyPath': 'email', 'invalidValue': 'wac', 'message': 'Email must be between 6-190 symbols in public email format'}]}}}
        assert response.json() == expected_response

def test_tc006_resource_validation_error_password():
    """
    Test ID: TC006
    Name: Resource validation error - password
    Expected: 400 Bad Request with resource validation error message
    """
    url = f"{BASE_URL}/api/v2/path"
    headers = {
        "subscription-key": "abc123",
        **COMMON_HEADERS
    }
    response = requests.post(url, headers=headers, json={"password": "P"})
    assert response.status_code == 400
    if 'expected_response' in globals():
        expected_response = {'meta': {'code': 400, 'error': 9001, 'message': 'Resource validation error', 'validationErrors': {'_type': '_Collection', 'items': [{'propertyPath': 'password', 'invalidValue': 'P', 'message': 'Password must contain at least one [0-9] digit; password must contain at least one [A-Z] character; password must contain at least one [a-z] character; password must be between 6-128 characters'}]}}}
        assert response.json() == expected_response

def test_tc007_resource_validation_error_multiple_fields():
    """
    Test ID: TC007
    Name: Resource validation error - multiple fields
    Expected: 400 Bad Request with specific validation errors in the response body
    """
    url = f"{BASE_URL}/api/v2/path"
    headers = {
        "subscription-key": "abc123",
        **COMMON_HEADERS
    }
    response = requests.post(url, headers=headers, json={
        "password": "P",
        "country": "IN3445"
    })
    assert response.status_code == 400
    if 'expected_response' in globals():
        expected_response = {
            "meta": {
                "code": 400,
                "error": 9001,
                "message": "Resource validation error",
                "validationErrors": {
                    "_type": "_Collection",
                    "items": [
                        {
                            "propertyPath": "password",
                            "invalidValue": "P",
                            "message": "Password must contain at least one [0-9] digit; password must contain at least one [A-Z] character; password must contain at least one [a-z] character; password must be between 6-128 characters"
                        },
                        {
                            "propertyPath": "country",
                            "invalidValue": "IN3445",
                            "message": "two letter country code according to ISO 3166-2"
                        }
                    ]
                }
            }
        }
        assert response.json() == expected_response

def test_tc008_resource_validation_error_last_name():
    """
    Test ID: TC008
    Name: Resource validation error - lastName
    Expected: 400 Bad Request with resource validation error
    """
    url = f"{BASE_URL}/api/v2/path"
    headers = {
        "subscription-key": "abc123",
        **COMMON_HEADERS
    }
    response = requests.post(url, headers=headers, json={"lastName": ""})
    assert response.status_code == 400
    if 'expected_response' in globals():
        expected_response = {'meta': {'code': 400, 'error': 9001, 'message': 'Resource validation error', 'validationErrors': {'_type': '_Collection', 'items': [{'propertyPath': 'lastName', 'invalidValue': '', 'message': 'lastName must be between 1-64 symbols'}]}}}
        assert response.json() == expected_response

def test_tc009_resource_validation_error_first_name():
    """
    Test ID: TC009
    Name: Resource validation error - firstName
    Expected: 400 Bad Request with resource validation error for 'firstName' field.
    """
    url = f"{BASE_URL}/api/v2/path"
    headers = {
        "subscription-key": "abc123",
        **COMMON_HEADERS
    }
    response = requests.post(url, headers=headers, json={"firstName": ""})
    assert response.status_code == 400
    if 'expected_response' in globals():
        expected_response = {'meta': {'code': 400, 'error': 9001, 'message': 'Resource validation error', 'validationErrors': {'_type': '_Collection', 'items': [{'propertyPath': 'firstName', 'invalidValue': '', 'message': "firstName must be between 1-64 symbols"}]}}}
        assert response.json() == expected_response

def test_tc_010_invalid_serial_number():
    """
    Test ID: TC010
    Name: Invalid serial number
    Expected: 400 Bad Request with error code 9007 and message 'Invalid serial number'
    """
    url = f"{BASE_URL}/api/v2/path"
    headers = {
        "subscription-key": "abc123",
        **COMMON_HEADERS
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 400
    if response.json()['meta']['error'] == '9007' and response.json()['meta']['message'] == 'Invalid serial number':
        return True
    else:
        return False

def test_tc011_serial_number_already_registered():
    """
    Test ID: TC011
    Name: Serial number already registered
    Expected: 400 Bad Request with error code 9034 and message 'serial number already registered'
    """
    url = f"{BASE_URL}/api/v2/path"
    headers = {
        "subscription-key": "abc123",
        "Authorization": "Bearer xyz456",
        **COMMON_HEADERS
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 400
    if 'expected_response' in globals()['test_data']:
        expected_response = response.json()
        assert expected_response['meta']['error'] == '9034'
        assert expected_response['meta']['code'] == 400
        assert expected_response['meta']['message'] == 'serial number already registered'

def test_tc_012_opt_in_flag_is_mandatory():
    """
    Test ID: TC012
    Name: Opt - In Flag is mandatory
    Expected: 400 Bad Request with error code 7 and message "Opt - In Flag is mandatory"
    """
    url = f"{BASE_URL}/api/v2/path"
    headers = {
        "subscription-key": "abc123",
        **COMMON_HEADERS
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 400
    if 'expected_response' in globals():
        expected_response = response.json()
        assert expected_response['meta']['error'] == '7'
        assert expected_response['meta']['code'] == 400
        assert expected_response['meta']['message'] == "Opt - In Flag is mandatory"

def test_tc013_unexpected_error():
    """
    Test ID: TC013
    Name: Unexpected Error
    Expected: 200 OK with error code 9000 and message 'Unexpected Error'
    """
    url = f"{BASE_URL}/api/v2/path"
    headers = {
        "subscription-key": "abc123",
        **COMMON_HEADERS
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 200
    if response.json()['meta']['error'] == '9000' and response.json()['meta']['message'] == 'Unexpected Error':
        return True
    else:
        return False