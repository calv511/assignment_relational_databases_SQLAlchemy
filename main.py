from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Boolean, select, update, delete
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship, DeclarativeBase, mapped_column, Mapped
from typing import List

engine = create_engine('sqlite:///shop.db')
Base = declarative_base
Session = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass

# Users
class User(Base):
    __tablename__ = 'users'

    # Columns: id(primary key), name(string), email(string,unique)
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30))
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)

    orders: Mapped[List["Order"]] = relationship(
        "Order",
        back_populates="user",
        cascade="all, delete-orphan"
    )

class Product(Base):
    __tablename__ = 'products'

    # Columns: id(primary key), name(string), price(integer)
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30))
    price: Mapped[int] = mapped_column()

    orders: Mapped[List["Order"]] = relationship("Order",back_populates="product")

class Order(Base):
    __tablename__ = 'orders'

    #Columns: id(primary key), user_id(foreign key to users.id), product_id(foreign key to products.id)
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    quantity: Mapped[int] = mapped_column()
    shipped: Mapped[bool] = mapped_column()

    user: Mapped["User"] = relationship("User",back_populates="orders")
    product: Mapped["Product"] = relationship("Product",back_populates="orders")


Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)

session = Session()

# Create 2 new users.
def create_users():
    new_user = User(name="Bob",email="bob@email.com")
    session.add(new_user)
    new_user = User(name="Alice",email="alice@email.com")
    session.add(new_user)
    session.commit()

# Create products
def create_products():
    product_computer = Product(name="Computer",price="1499")
    product_laptop = Product(name="Laptop", price="999")
    product_phone = Product(name="Phone", price="799")
    session.add_all([product_computer, product_laptop, product_phone])
    session.commit

#Create orders
def create_orders():
    new_order = Order(user_id = 1, product_id = 1, quantity = 1, shipped=False)
    session.add(new_order)
    new_order = Order(user_id=2, product_id=3, quantity = 2, shipped=True)
    session.add(new_order)
    new_order = Order(user_id = 1, product_id = 2, quantity = 1, shipped=True)
    session.add(new_order)
    new_order = Order(user_id = 2, product_id = 1, quantity = 1, shipped=False)
    session.add(new_order)

    session.commit

# Print products
def print_products():
    print("--------Products-------")
    product_query = select(Product)
    for product in session.scalars(product_query):
        print(f"{product.name} ${product.price}")
    print("-----------------------")

# Print users
def print_users():
    print("------USERS------------")
    for user in session.scalars(user_query):
        print(f"{user.name} <{user.email}>")
    print("-----------------------")

# Call users, products, and orders
create_users()
create_products()
create_orders()

user_query = select(User)
print_users()
print_products()

order_query = select(Order)
# Print orders
for order in session.scalars(order_query):
    print(f"{order.user.name} purchased: {order.product.name} | quantity: {order.quantity} | Shipped: {order.shipped}")

# Update computer to a reduced price
stmt = (
    update(Product)
    .where(Product.name == "Computer")
    .values(price = 999)
)
session.execute(stmt)
session.commit()
print("")
print("Computer is on sale, updated prices below: ")
print_products()

# Delete a user and display the new user list
print("")
print("Deleting user 1...")
stmt = delete(User).where(User.id == 1)
session.execute(stmt)
session.commit()
print("Updated user list:")
print_users()
