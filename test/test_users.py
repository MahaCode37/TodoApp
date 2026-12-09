from .utils import *
from routers.users import get_db, get_current_user
from fastapi import status

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

def test_return_users(test_user):
    response = client.get("/users")
    assert response.status_code == status.HTTP_200_OK
    assert response.json()['username'] == 'lovepythontest'
    assert response.json()['email'] == 'python@email.com'
    assert response.json()['first_name'] == 'raja'
    assert response.json()['last_name'] == 'maha'
    assert response.json()['role'] == 'admin'
    assert response.json()['phone_number'] == '448689876'
def test_change_password_success(test_user):
    response = client.put("/users/password",json={"password":"testpassword",
                                                  "new_password":"newpassword"})
    assert response.status_code == status.HTTP_204_NO_CONTENT

def test_change_password_invalid_current_password(test_user):
    response = client.put("/users/password",json={"password":"wrong_password",
                                                  "new_password":"newpassword"})
    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    assert response.json() == {'detail': 'Error on Password change'}

def test_change_phone_number_success(test_user):
    response = client.put("/users/phonenumber/222222222")
    assert response.status_code == status.HTTP_204_NO_CONTENT

