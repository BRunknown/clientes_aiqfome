from http import HTTPStatus

from factory import Factory, Faker

from clientes_aiqfome.schemas import CustomerSchema


class CustomerFactory(Factory):
    class Meta:
        model = CustomerSchema

    name = Faker('name', locale='pt_BR')
    email = Faker('email', locale='pt_BR')
    password = Faker('password')


def test_create_customer(client):
    fake_customer = CustomerFactory()

    response = client.post(
        '/customers',
        json=fake_customer.dict(),
    )

    assert response.status_code == HTTPStatus.CREATED
    assert dict(response.json())['name'] == fake_customer.dict()['name']
    assert dict(response.json())['email'] == fake_customer.dict()['email']


def test_read_users(client):
    response = client.get('/customers')
    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'users': []}
