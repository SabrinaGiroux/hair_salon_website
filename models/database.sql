DROP TABLE IF EXISTS users CASCADE;
DROP TABLE IF EXISTS reports CASCADE;
DROP TABLE IF EXISTS appointments CASCADE ;
DROP TABLE IF EXISTS services CASCADE ;

CREATE TABLE users (
    user_id serial primary key,
    is_active numeric(1) default (1),
    user_type varchar default ('client'),
    access_level numeric(1) default (0),
    username varchar NOT NULL UNIQUE,
    email varchar,
    name varchar unique,
    user_image varchar default('profile-placeholder.jpeg'),
    password varchar not null,
    phone_number varchar,
    address varchar default ('Montreal'),
    age numeric(4) default (18),
    pay_rate numeric(5,2),
    specialty varchar,
    warnings numeric(1),
    is_blocked boolean default false
    CONSTRAINT check_warnings CHECK (warnings >= 0 and warnings < 4)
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
    rating INT,
    writer_id INT UNIQUE NOT NULL,
    CONSTRAINT report_appointment_fk FOREIGN KEY (appointment_id)
        REFERENCES appointments(appointment_id),
    CONSTRAINT report_writer_fk FOREIGN KEY(writer_id)
                    REFERENCES users(user_id)
);

CREATE TABLE admin_log (
    id SERIAL PRIMARY KEY,
    user_id int references users(user_id)
    date date default current_date
    message varchar
)

-- Insert required users for admins
INSERT INTO users (is_active, user_type, access_level, username, email, name, user_image, password, phone_number, address, age, pay_rate, specialty, warnings, is_blocked)
VALUES
(0, 'admin_user', 2, 'user_manager1', 'email@example.com', 'user', null, 'scrypt:32768:8:1$LaamFZo2AWIncxx4$42e245f156b010ccd4bc5684e8e4c79995777f48202b56fda97f2cbd63498d2a8f129d88e9624a2351d45a8dabf9e6099dfd97588f26d03d98f28caa3cae9695', '000-000-0000', 'Montreal', 22, '20', null, 0, false),
(0, 'admin_appoint', 3, 'appoint_manager1', 'email@example.com', 'appoint', null, 'scrypt:32768:8:1$hW3eRf77xRKEPck4$3dfed2d9c2d887445e92505ca6d32a2ea273a4b9d79c97856a9f9795a342fbe3335d77cdf57dd38ad1a5297271cce4dc748f5d234de517df6f07691ed85c117e', '000-000-0000', 'Montreal', 22, '20', null, 0, false),
(0, 'admin_super', 4, 'nasr', 'nasr@example.com', 'nasr', null, 'scrypt:32768:8:1$W3tYaxk7citXdVrg$7a5592249f2fa9c660cac9fd7e1072b4ebd8723352b59bb602c24b193f1f655e7ab549b005a3a3c541153bbc75cc6f120a38e385c29289a1f7da57cdcf62ea97', '000-000-0000', 'Montreal', 22, '20', null, 0, false),
(0, 'admin_super', 4, 'sabrina', 'sabrina@example.com', 'sabrina', null, 'scrypt:32768:8:1$h6HZ7gm7CPIgJVJY$234f75e9e52a2f6121f2bd7b821ba31e979c32069fc704ad712e05a8d21bdd32f093cd508e2c00fb566994a57cc8f7e97c470402a6cfbf3bf16fb9aab6084a15', '000-000-0000', 'Montreal', 22, '20', null, 0, false),
(0, 'admin_super', 4, 'melania', 'melania@example.com', 'melania', null, 'scrypt:32768:8:1$VuKiFrCn0t0ZEgOy$37d0efc9337b6c1fd6c7bc3211a16958c319a72846135f5f789085ab7be225c79a32887829f5aefbf7734f8e3244e44552f0065ec33c77a9fd633da1f3ed8bc2', '000-000-0000', 'Montreal', 22, '20', null, 0, false);
