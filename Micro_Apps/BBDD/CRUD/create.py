"""Creation module"""
from mysql.connector import errors as my_db_error
from mysql.connector import errorcode as errcod
from exceptions.database_exceptions import AppDatabaseError, AppDataError, ScriptError
from Micro_Apps.BBDD.CRUD.verify import rollback_status as rb
from Micro_Apps.BBDD.CRUD.verify import cursor_status as ce


def new_driver(conn, name, lastname, cell_phone):
    """This function, allows to create new drivers in the database for the
    application """
    try:
        cursor = conn.cursor()
        query = "INSERT INTO Drivers (Driver_Name, Driver_Lastname, " \
            "Phone_Number) VALUES (%s, %s, %s)"
        values = (name, lastname, cell_phone)
        cursor.execute(query, values)
        conn.commit()
        ce(cursor)
    except my_db_error.ProgrammingError as e:
        rb(conn)
        ce(cursor)
        raise ScriptError(
            "The creation module script has a syntax error"+f"{e.__cause__}") from e

    except my_db_error.DataError as e:
        detailed_error = e.__cause__  # For logging managment (future versions)
        raise AppDataError("One of the data inserted in the query must had be unvalid on its"
                           f"field please check your data\n {values},\n") from e

    except my_db_error.IntegrityError as e:
        detailed_error = e.__cause__  # For logging managment (future versions)
        if e.errno == errcod.ER_DUP_ENTRY:
            # For logging managment (future versions)
            detailed_error = e.__cause__
            raise AppDataError("The phone number is already assigned") from e
        raise AppDataError(f"The type of your data must be wrong, please check if your values:\n"
                           f"{values}\n are correct, please check if for example you are not\n"
                           "trying to insert a number in the name or lastname fields") from e

    except my_db_error.InterfaceError as e:
        detailed_error = e.__cause__  # For logging managment (future versions)
        raise AppDatabaseError("There is a problem with the connection to the Database\n"
                               "Please wait until the app tries to reconnect,\n"
                               "if this problem remains, please contact suport") from e

    except my_db_error.InternalError as e:
        detailed_error = e.__cause__  # For logging managment (future versions)
        raise AppDatabaseError(
            "The database engine is having an internal error, please wait,"
            "check the Data Base server, or contact support") from e

    except my_db_error.OperationalError as e:
        detailed_error = e.__cause__  # For logging managment (future versions)
        raise AppDatabaseError("The operation could not be realize") from e

    except my_db_error.NotSupportedError as e:
        detailed_error = e.__cause__
        raise AppDatabaseError from e

    except my_db_error.Error:
        rb(conn)
        ce(cursor)


def new_truck(conn, size, rented_by, rental_company, license_plate, vin_num,
              truck_number, driver_assigned):
    """This function allows to register new trucks into ythe database for the application"""
    try:
        cursor = conn.cursor()
        query = "INSERT INTO Trucks(Truck_Size, Rented_by, Rental_Company, " \
            "License_Plate, Truck_Number, VIN_Number, Driver_Assigned) " \
            "VALUES(%s, %s, %s, %s, %s, %s, %s)"
        values = (size, rented_by, rental_company, license_plate,
                  truck_number, vin_num, driver_assigned)
        cursor.execute(query, values)
        conn.commit()

    except my_db_error.ProgrammingError as e:
        detailed_error = e.__cause__
        raise ScriptError from e

    except my_db_error.DataError as e:
        detailed_error = e.__cause__  # For logging managment (future versions)
        raise AppDataError from e

    except my_db_error.IntegrityError as e:
        detailed_error = e.__cause__  # For logging managment (future versions)
        raise AppDataError from e

    except my_db_error.InterfaceError as e:
        detailed_error = e.__cause__  # For logging managment (future versions)
        raise AppDatabaseError from e

    except my_db_error.InternalError as e:
        detailed_error = e.__cause__  # For logging managment (future versions)
        raise AppDatabaseError from e

    except my_db_error.OperationalError as e:
        detailed_error = e.__cause__  # For logging managment (future versions)
        raise AppDatabaseError from e

    except my_db_error.NotSupportedError as e:
        detailed_error = e.__cause__
        raise AppDatabaseError from e

    except my_db_error.Error:
        rb(conn)
        ce(cursor)
