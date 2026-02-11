from http import HTTPStatus

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from clientes_aiqfome.database import get_session
from clientes_aiqfome.models import Customer
from clientes_aiqfome.schemas import (
    CustomerList,
    CustomerPublic,
    CustomerSchema,
)

app = FastAPI()


@app.get('/', status_code=HTTPStatus.OK, response_model=CustomerSchema)
def read_root():
    return {'message': 'olá mundo'}


@app.post(
    '/customers', status_code=HTTPStatus.CREATED, response_model=CustomerPublic
)
def create_customer(
    customer: CustomerSchema, session: Session = Depends(get_session)
):
    db_customer = session.scalar(
        select(Customer).where((Customer.email == customer.email))
    )

    if db_customer:
        raise HTTPException(
            status_code=HTTPStatus.CONFLICT, detail='Email already exists'
        )

    db_customer = Customer(
        name=customer.name,
        password=customer.password,
        email=customer.email,
    )

    session.add(db_customer)
    session.commit()
    session.refresh(db_customer)

    return customer


@app.get('/customers/{customer_id}', response_model=CustomerList)
def read_customers(
    skip: int = 0, limit: int = 100, session: Session = Depends(get_session)
):
    customers = session.scalars(
        select(Customer).offset(skip).limit(limit)
    ).all()
    return {'customers': customers}


@app.put('/customers/{customer_id}')
def update_customer(): ...


@app.delete('customers/{customer_id}')
def delete_customer(): ...
