import os
import psycopg2
from config import Config


class Database:
    def __init__(self, autocommit=True):
        self.__connection = self.__connect()
        self.__connection.autocommit = autocommit

    # -----------------------------------
    def __connect(self):
        return psycopg2.connect(
            dbname=Config.DB_NAME,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            host=Config.DB_HOST,
            port=Config.DB_PORT
        )
    def __reconnect(self):
        try:
            self.close()
        except psycopg2.Error as f:
            pass
        self.__connection = self.__connect()
     # ----------------------------------
    def  db_conn (self): 
        return self.__connection
     # ----------------------------------
    def close(self):
        '''Closes the connection'''
        if self.__connection is not None:
            self.__connection.close()
            self.__connection = None
     # ----------------------------------
    def get_cursor(self):
            for i in range(3):
                try:
                    return self.__connection.cursor()
                except Exception as e:
                    # Might need to reconnect
                    self.__reconnect()
     # -----------------------------------
    def __run_file(self, file_path):
        statement_parts = []
        with self.__connection.cursor() as cursor:
            # pdb.set_trace()
            with open(file_path, 'r') as f:
                for line in f:
                    if line[:2]=='--': continue
                    statement_parts.append(line)
                    if line.strip('\n').strip('\n\r').strip().endswith(';'):
                        statement = "".join( statement_parts).strip().rstrip(';')
                        if statement:
                            try:
                                cursor.execute(statement)
                            except Exception as e:
                                print(e)
                        statement_parts = []
     # ----------------------------------
    def run_sql_script(self, sql_filename):
        if os.path.exists(sql_filename):
            self.__connect()
            self.__run_file(sql_filename)
            self.close()
        else:
            print('Invalid Path', sql_filename)

    # ===========================================================================
    # ----------------DML  (CRUD) queries (retrieve, insert, update, delete -----
    # ===========================================================================
 


    # ---------------
    # --- Reports ---
    # ---------------
    
    def get_report(self, cond):
        '''Returns a report'''
        qry = f'SELECT * from reports WHERE {cond}'
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                return curr.fetchone()
            except Exception as e:
                print(e)

    def get_reports(self, cond="true"): 
        '''Returns a list of reports'''
        qry = f'SELECT * from reports WHERE {cond}'
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                return curr.fetchall()
            except Exception as e:
                print(e)

    def add_report(self, fields, values):
        '''Add a report to the database'''

        qry = f'INSERT INTO reports ({fields}) VALUES ({values})'
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                self.__connection.commit()
                return True
            except Exception as e:
                print(e)
                return False

    def delete_report(self, cond):
        '''Delete a report from the database'''

        qry = f'DELETE FROM reports WHERE {cond}'
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                self.__connection.commit()
                return True
            except Exception as e:
                print(e)
                return False

    def update_report(self, fields_values, cond):
        '''Update a report'''
        qry = f'UPDATE reports SET {fields_values} WHERE {cond}'
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                self.__connection.commit()
                return True
            except Exception as e:
                print(e)
                return False
            
    def get_report_writer(self, report_id):
        '''Returns a report'''
        qry = f'SELECT u.* FROM users as u JOIN reports as r on r.writer_id = u.user_id WHERE r.report_id = {report_id}'
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                return curr.fetchone()
            except Exception as e:
                print(e)

    # -----------
    # -- Users --
    # ----------- 

    def get_user(self, cond):
        '''Returns a user'''
        qry = f'SELECT * from users WHERE {cond}'
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                return curr.fetchone()
            except Exception as e:
                print(e)
    
    def get_user_by_id(self, id):
        '''Returns an User object based on the provided condition'''
        qry = f'select * from users where user_id = {id}'
        with self.__connection.cursor() as curr:
            try:
                curr.execute(qry)
                user_data = curr.fetchone()
                if user_data:
                    is_blocked_from_db = user_data[15]
                    is_blocked_python = bool(is_blocked_from_db) if is_blocked_from_db is not None else False
                    user_list = list(user_data)
                    user_list[15] = is_blocked_python
                    return tuple(user_list)
                return None
            except Exception as e:
                print(f" Error getting user: {e}")
                return
            
    # ---------------------
    def get_user_by_username(self, username):
        '''Returns an User object based on the provided condition'''
        qry = f"select * from users where username = '{username}'"
        with self.__connection.cursor() as curr:
            try:
                curr.execute(qry)
                user_data = curr.fetchone()
                if user_data:
                    is_blocked_from_db = user_data[15]
                    is_blocked_python = bool(is_blocked_from_db) if is_blocked_from_db is not None else False
                    user_list = list(user_data)
                    user_list[15] = is_blocked_python
                    return tuple(user_list)
                return None
            except Exception as e:
                print(f" Error getting user: {e}")
                return

    def get_users(self, cond="true"): 
        '''Returns a list of users'''
        qry = f'SELECT * from users WHERE {cond}'
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                return curr.fetchall()
            except Exception as e:
                print(e)

    def add_user(self, user):
        '''Add a user to the database'''

        qry = f"INSERT INTO users(is_active, user_type, access_level, username, email, name, password, phone_number, address, pay_rate, specialty, warnings, is_blocked) VALUES ('{user.is_signed_in}', '{user.user_type}', '{user.access_level}', '{user.username}', '{user.email}', null, '{user.password}', null, null, null, null, 0, false) RETURNING user_id"
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                self.__connection.commit()
                new_user_id = curr.fetchone()[0]
                return new_user_id
            except psycopg2.errors.UniqueViolation as e:
                self.__connection.rollback()
                raise psycopg2.IntegrityError("Username or email already exists") from e
            except Exception as e:
                print(e)
                return False

    def delete_user(self, user_id):
        '''Delete a user from the database'''

        qry = f"DELETE FROM users WHERE user_id = '{user_id}'"
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                self.__connection.commit()
                return True
            except Exception as e:
                print(e)
                return False

    def update_user(self, user):
        '''Update a user'''
        qry = f"UPDATE users SET name='{user.name}', email='{user.email}', phone_number='{user.phone_number}', address='{user.address}', age='{user.age}', warnings='{user.warnings}', is_blocked='{user.is_blocked}', user_image='{user.profile_image}', specialty='{user.specialty}' WHERE user_id={user.id}"
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                self.__connection.commit()
                return True
            except Exception as e:
                print(e)
                return False

    def update_user_password(self, user_id, new_password):
        '''Update a user'''
        qry = f"UPDATE users SET password='{new_password}' WHERE user_id={user_id}"
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                self.__connection.commit()
                return True
            except Exception as e:
                print(e)
                return False




    # ------------------
    # -- Appointments --
    # ------------------

    def get_appointment(self, cond="true"):
        '''Returns an appointment'''
        qry = f'SELECT * from appointments WHERE {cond}'
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                return curr.fetchone()
            except Exception as e:
                print(e)

    def get_appointments(self, cond="true"): 
        '''Returns a list of appointments'''
        qry = f'SELECT * from appointments WHERE {cond}'
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                return curr.fetchall()
            except Exception as e:
                print(e)

    def add_appointment(self, appointment):
        '''Add an appointment to the database'''

        qry = f"""
        INSERT INTO appointments (status, approved, date, start_time, duration, venue, client_id, staff_id, client_name, staff_name, nber_services, update_initiator_id, cancel_initiator_id)
        VALUES ('{appointment.status}', {appointment.approved}, '{appointment.date}', '{appointment.start_time}', '{appointment.duration}', '{appointment.venue}', '{appointment.client_id}', '{appointment.staff_id}', '{appointment.client_name}', '{appointment.staff_name}', '{appointment.nbr_services}', '{appointment.update_initiator_id}', {appointment.cancel_initiator_id})
        """
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                self.__connection.commit()
            except Exception as e:
                print(e)

    def delete_appointment(self, appointment):
        '''Delete an appointment from the database'''

        qry = f"DELETE FROM appointments WHERE appointment_id = '{appointment.id}'"
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                self.__connection.commit()
                return True
            except Exception as e:
                print(e)
                return False

    def update_appointment(self, appointment):
        '''Update an appointment'''
        cancel_initiator_id = "'" + str(appointment.cancel_initiator_id) + "'" if appointment.cancel_initiator_id else 'NULL'
        qry = f"UPDATE appointments SET status = '{appointment.status}', approved = '{appointment.approved}', date = '{appointment.date}', start_time = '{appointment.start_time}', duration = '{appointment.duration}', venue = '{appointment.venue}', client_id = '{appointment.client_id}', staff_id = '{appointment.staff_id}', client_name = '{appointment.client_name}', staff_name = '{appointment.staff_name}', nber_services = '{appointment.nbr_services}', update_initiator_id = '{appointment.update_initiator_id}', cancel_initiator_id = {cancel_initiator_id} WHERE appointment_id = {appointment.id}"
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                self.__connection.commit()
                return True
            except Exception as e:
                print(e)
                return False
            
    def get_appointments_without_report(self, cond="true"): 
        '''Returns a list of appointments without a report'''
        qry = f'SELECT a.* from appointments as a LEFT JOIN reports as r on a.appointment_id = r.appointment_id WHERE r.appointment_id is null and {cond}'
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                return curr.fetchall()
            except Exception as e:
                print(e)

    def get_specialists(self):
        '''Returns an appointment'''
        qry = f"SELECT DISTINCT name from users WHERE user_type = 'staff' "
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                return curr.fetchall()
            except Exception as e:
                print(e)
    
    def get_appointmemt_owners(self, appointment):
        '''Returns owners (client and specialist) of given appointment'''
        qry = f'SELECT DISTINCT client_id, staff_id from appointments WHERE appointment_id = {appointment.id}'
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                return curr.fetchall()
            except Exception as e:
                print(e)
    
    def get_specialist_appointment_by_name(self, specialist_name):
        '''returns all appointments of a specialist using their name'''
        qry = f"""
        SELECT
            a.*
        FROM
            appointments a
        JOIN users u ON a.staff_id = u.user_id
        WHERE u.name = '{specialist_name}';"""
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                return curr.fetchall()
            except Exception as e:
                print(e)

    def get_client_appointment_by_username(self, client_username):
        '''returns all appointments of a client using their name'''
        qry = f"""
        SELECT
            a.*
        FROM
            appointments a
        JOIN users u ON a.client_id = u.user_id
        WHERE u.username = '{client_username}';"""
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                return curr.fetchall()
            except Exception as e:
                print(e)

    # --------------
    # -- Services --
    # --------------

    def get_service(self, cond):
        '''Returns an service'''
        qry = f'SELECT * from services WHERE {cond}'
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                return curr.fetchone()
            except Exception as e:
                print(e)

    def get_services(self, cond="true"): 
        '''Returns a list of services'''
        qry = f'SELECT * from services WHERE {cond}'
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                return curr.fetchall()
            except Exception as e:
                print(e)

    def add_service(self, service):
        '''Add an service to the database'''

        qry = f"INSERT INTO services (appointment_id, service_name, service_duration, service_price) VALUES ({service.appointment_id}, '{service.service_name}', '{service.service_duration}', {service.service_price})"
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                self.__connection.commit()
            except Exception as e:
                print(e)
    
    def delete_service(self, service_id):
        '''Delete a service from the database'''

        qry = f'DELETE FROM services WHERE service_id = {service_id}'
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                self.__connection.commit()
            except Exception as e:
                print(e)

    # --------------
    # -- Admin Log -
    # --------------

    def add_log(self, values):
        '''Adds a log to admin log table'''
        qry = f'INSERT INTO admin_log (user_id, message) VALUES ({values})'
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                self.__connection.commit()
            except Exception as e:
                print(e)

    def get_logs(self, cond="true"): 
        '''Returns a list of logs'''
        qry = f'SELECT * from admin_log WHERE {cond}'
        with self.get_cursor() as curr:
            try:
                res = curr.execute(qry)
                return curr.fetchall()
            except Exception as e:
                print(e)

# ===========================================================================
# Run 'python -m models.database' to update our database structure

db = Database()

if __name__ == '__main__':
    # pdb.set_trace()
    db.run_sql_script('models/database.sql')