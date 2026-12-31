"""Services is the module taht will handle all the 
management of thje Micro Services or micro apps that 
will be used in this application."""
# from interface.main_interface import interface as innt
from Models.drivers import Driver as dr


def service(connection, operation, model):
    """This function will manage the services of the application, it will
    receive the operation and the model that the user wants to operate over,
    and it will send them to the proper micro service to be managed."""

    print(operation, model)
    try:
        if operation == "create":
            if model == "driver":
                name = input(
                    "Please, now insert the name of the new driver:\n\n>> ")
                name = name.strip().title()
                if not name:
                    raise ValueError(
                        "The name of the driver can not be empty.")
                if not name.isalpha():
                    raise ValueError(
                        "The name of the driver can only contain letters.")
                lastname = input(
                    "Insert the lastname of the new driver:\n\n>>")
                lastname = lastname.strip().title()
                if not lastname:
                    raise ValueError(
                        "The lastname of the driver can not be empty.")
                if not lastname.isalpha():
                    raise ValueError(
                        "The lastname of the driver can only contain letters.")
                cellphone = input(
                    "Insert the new driver's phone number:\n\n>>")
                cellphone = cellphone.strip()
                if not cellphone:
                    raise ValueError(
                        "The phone number of the driver can not be empty.")
                if not cellphone.isdigit():
                    raise ValueError(
                        "The phone number of the driver can only contain numbers.")
                new_driver = dr(connection, name, lastname, cellphone)
                new_driver.new_driver()
    except ValueError as e:
        print(f"Error in the service: {e}")
    except ModuleNotFoundError as e:
        print(
            f"Something went wrong with the imported modules, please\ncheck the imports\n{e}")
    else:
        print(
            f"The new driver {name} {lastname} has been added to your database")
    finally:
        pass


# print("Hello world")
