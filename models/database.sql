DROP TABLE IF EXISTS users CASCADE;
DROP TABLE IF EXISTS reports CASCADE;
DROP TABLE IF EXISTS appointments CASCADE ;
DROP TABLE IF EXISTS services CASCADE ;

CREATE TABLE users (
    user_id serial primary key,
    is_active numeric(1) default (1),
    user_type varchar default ('client'),
    access_level numeric(1) default (0),
    username varchar(15) NOT NULL UNIQUE,
    email varchar(120),
    name varchar(50) unique,
    user_image varchar(80) default('default-user.png'),
    password varchar(80) not null,
    phone_number varchar(15),
    address varchar(15) default ('Montreal'),
    age numeric(4) default (18),
    pay_rate numeric(5,2),
    specialty varchar(15)
);

CREATE TABLE appointments (
    appointment_id SERIAL PRIMARY KEY,
    status VARCHAR(25),
    approved BOOLEAN,
    date DATE,
    start_time TIME,
    end_date TIME,
    venue VARCHAR(25),
    client_id INT UNIQUE NOT NULL,
    staff_id INT UNIQUE NOT NULL,
    client_name VARCHAR(50),
    staff_name VARCHAR(50),
    nber_services INT,
    update_initiator_id INT UNIQUE NOT NULL,
    cancel_initiator_id INT UNIQUE NOT NULL,
    client_report_id INT UNIQUE,
    staff_report_id INT UNIQUE,
    CONSTRAINT client_id_fk FOREIGN KEY (client_id)
        REFERENCES users(user_id),
    CONSTRAINT staff_id_fk FOREIGN KEY (staff_id)
        REFERENCES users(user_id),
    CONSTRAINT client_name_fk FOREIGN KEY (client_name)
        REFERENCES users(name),
    CONSTRAINT staff_name_fk FOREIGN KEY (staff_name)
        REFERENCES users(name),
    CONSTRAINT update_initiator_id_fk FOREIGN KEY (update_initiator_id)
        REFERENCES users(user_id),
    CONSTRAINT cancel_initiator_id_fk FOREIGN KEY (cancel_initiator_id)
        REFERENCES users(user_id),
    CONSTRAINT client_report_fk FOREIGN KEY (client_report_id)
        REFERENCES users(user_id),
    CONSTRAINT staff_report_fk FOREIGN KEY (staff_report_id)
        REFERENCES users(user_id)
);


CREATE TABLE services (
    service_id serial primary key,
    appointment_id integer references appointments(appointment_id),
    service_name varchar(35),
    service_duration numeric,
    service_price numeric(5,2),
    service_materials varchar(35)
);

CREATE TABLE reports (
    report_id SERIAL PRIMARY KEY,
    appointment_id INT,
    date DATE,
    feedback VARCHAR(500),
    rating INT CHECK (rating > 0 and rating < 6),
    writer_id INT UNIQUE NOT NULL,
    CONSTRAINT report_appointment_fk FOREIGN KEY (appointment_id)
        REFERENCES appointments(appointment_id),
    CONSTRAINT report_writer_fk FOREIGN KEY(writer_id)
                    REFERENCES users(user_id)
);
