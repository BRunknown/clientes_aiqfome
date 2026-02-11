from datetime import datetime

from sqlalchemy import func
from sqlalchemy.orm import Mapped, mapped_column, registry

table_registry = registry()


@table_registry.mapped_as_dataclass
class Customer:
    __tablename__ = 'tb_sor_customers_aiqfome'

    id: Mapped[int] = mapped_column(init=False, primary_key=True)
    name: Mapped[str]
    password: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)
    created_at: Mapped[datetime] = mapped_column(
        init=False, server_default=func.now()
    )


# @table_registry.mapped_as_dataclass
# class Product:
#     __tablename__ = 'tb_sor_produtos_aiqfome'
#     ...
