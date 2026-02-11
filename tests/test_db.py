from dataclasses import asdict

from sqlalchemy import select

from clientes_aiqfome.models import Customer


def test_create_customer(session, mock_db_time):
    with mock_db_time(model=Customer) as time:
        new_user = Customer(
            name='teste', password='segredo', email='teste@test'
        )
        session.add(new_user)
        session.commit()

    customer = session.scalar(select(Customer).where(Customer.name == 'teste'))

    assert asdict(customer) == {
        'id': 1,
        'name': 'teste',
        'password': 'segredo',
        'email': 'teste@test',
        'created_at': time,
    }
