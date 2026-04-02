from eapp.test.test_base import test_client,test_app

def test_pay_success(test_client, mocker):
    class FakeUser:
        is_authenticated = True

    # mocker.patch('flask_login.utils._get_user', return_value = FakeUser())
    with test_client.session_transaction() as sess:
        sess['cart'] = {
            "2": {
                "id": "2",
                "name": "aaaa",
                "price": 50,
                "quantity": 2
            }
        }

    mocker_receipt = mocker.patch('eapp.dao.add_receipt',)

    res = test_client.post('/api/pay')

    data = res.get_json()
    assert data['status'] == 200

    with test_client.session_transaction() as sess:
        assert 'cart' not in sess

    mocker_receipt.assert_called_once()







