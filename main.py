"""Main.py
        This script is the backbone of the program, 
        who will start and handle the begining of the program."""
from Micro_Apps.BBDD.connection import connection as connect
# from Services.main_service import service as serv
from interface.main_interface import interface as inter


def main_process(connection):
    """This function starts the app"""
    try:
        while True:
            result = inter(connection)
            if result is False:
                break
    except ValueError as e:
        print(f"The values inserted are wrong {e}")
        connection.rollback()
    else:
        print("Everything was excecuted right")
        # connection.commit()
    finally:
        print("")
        connection.close()


conn = connect
main_process(conn)
