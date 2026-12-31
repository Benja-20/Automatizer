"""This module will handle the functions that are allowing to check the status of all 
the operations realized over the database."""
from mysql.connector import errors as my_db_error
from exceptions.database_exceptions import AppDatabaseError


def conn_status(connection):
    """This function will be executed """
    if connection.is_connected() is True:
        pass
    else:
        print("Connection failed, please check the database engine")
        return False


def rollback_status(connection):
    """Checking if the connection fell before the rollback operation"""
    try:
        connection.rollback()
    except (my_db_error.OperationalError, my_db_error.InterfaceError,
            my_db_error.InternalError) as e:
        print(e)
        raise AppDatabaseError(
            f"Error in the database: {e.__cause__}") from e


def cursor_status(cursor):
    """This fuctions checks if the cursor fails at the moment to close it"""
    try:
        print("Cursor closing...")
        cursor.close()
    except (my_db_error.OperationalError, my_db_error.InterfaceError,
            my_db_error.InternalError) as e:
        raise AppDatabaseError from e
