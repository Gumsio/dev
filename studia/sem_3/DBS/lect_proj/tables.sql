CREATE TABLE customers(
    customer_id SERIAL PRIMARY KEY,
    first_name VARCHAR(255) NOT NULL,
    surname VARCHAR(255) NOT NULL,
    shipping_address VARCHAR(255) NOT NULL UNIQUE,
    credit_card_number VARCHAR(16) NOT NULL UNIQUE
);

CREATE TABLE agents(
    agent_id SERIAL PRIMARY KEY,
    first_name VARCHAR(255) NOT NULL,
    surname VARCHAR(255) NOT NULL,
    phone_number VARCHAR(9) NOT NULL UNIQUE,
    dept_id SERIAL REFERENCES departments(dept_id)
);

CREATE TABLE departments(
    dept_id SERIAL PRIMARY KEY,
    dept_name VARCHAR(255) NOT NULL
);

CREATE TABLE orders(
    order_id SERIAL PRIMARY KEY,
    customer_id SERIAL REFERENCES customers(customer_id),
    agent_id SERIAL REFERENCES agents(agent_id),
    order_status VARCHAR(255) NOT NULL
);

CREATE TABLE items(
    item_id SERIAL PRIMARY KEY,
    item_type_id SERIAL REFERENCES item_types(item_type_id),
    order_id SERIAL REFERENCES orders(order_id),
    amount INTEGER NOT NULL
);

CREATE TABLE item_types(
    item_type_id SERIAL PRIMARY KEY,
    item_name VARCHAR(255) NOT NULL UNIQUE,
    amount_left INTEGER NOT NULL,
    price FLOAT NOT NULL
);

