"""This module is going to contain ther structure of the 
Truscks' model, and the methods that will be use to operate over the databse table 'Trucks'"""
from Micro_Apps.BBDD.CRUD.create import new_truck as nt


class Truck():
    """Truck model for the app, its methods operate over the 
    database table 'Trucks' """

    def __init__(self, connection, truck_size, rented_by, rental_company,
                 license_plate, truck_number, vin_number, driver_assigned):
        self.size = truck_size
        self.rented_by = rented_by
        self.rental_company = rental_company
        self.license_plate = license_plate
        self.truck_number = truck_number
        self.vin_number = vin_number
        self.driver_assigned = driver_assigned
        self.connection = connection

    def new_truck(self):
        """This is the method that allows to register a new truck into its table"""
        try:
            nt(self.connection, self.size, self.rental_company,
               self.license_plate, self.vin_number, self.truck_number, self.driver_assigned)
