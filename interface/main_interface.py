"""Interface modulule will manage all the queries that the user
will realize to this applicastion, and send them to Service so the
data and queries could be manage by their proper micro service."""
# from mysql.connector import errors as my_db_errors
from Services.main_service import service as serv


def interface(connection):
    """Prototype of the interface for the application (GUI in future versions)"""
    try:
        operations = "the options for the operations are:\n" \
            "1. Create\n" \
            "2. Search\n" \
            "3. Update\n" \
            "4. Delete\n\n >> "
        models = "The models that you can operate over are:\n" \
            "1. Driver\n" \
            "2. Trucks\n\n >> "
        initial_message = "Hello user! Welcome to your logistics automatizer app.\n" \
            "please let us know which operation do you want to perform.\n" \
            "Or you can type 'exit' to close the application."
        print(initial_message)

        operation = input(operations)
        operation = operation.strip().lower()
        if operation == "exit":
            return False
        model = input(models)
        model = model.strip().lower()
        if model == "exit":
            return False
        return serv(connection, operation, model)
    # Database errors

    except Exception as e:
        print(f"Error test \n{e}")
