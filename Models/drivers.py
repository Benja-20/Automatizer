"""This model contains the strucutre for the 'Drivers' object
and its methods to Operate its table in the database"""
from Micro_Apps.BBDD.CRUD.create import new_driver as nd


class Driver():
    """Driver's model for the app, its methods operate over the
    database table 'Drivers' """

    def __init__(self, connection, name, lastname, cell_phone):
        self.name = name
        self.lastname = lastname
        self.cell_phone = cell_phone
        self.connection = connection

    def new_driver(self):
        """This method calls the creation function from the database
        to insert a new driver into its table, it passes the name,
        lastname and cell phone of the driver as valid arguments."""
        try:
            nd(self.connection, self.name, self.lastname, self.cell_phone)
        except ValueError as e:
            print(f"Error creating the new driver in the database:\n{e}")
        else:
            print("The new driver:\n"
                  f"Name: {self.name}\n"
                  f"Last Name: {self.lastname}\n"
                  f"Cell Phone: {self.cell_phone}\n"
                  "has been created successfully in the database.")
        finally:
            pass
            # print("Query excecuted\n\n")
