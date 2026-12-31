"""This module will handle the spacific exceptions created for this app."""


class AppBaseError(Exception):
    """Base error for the app"""


class AppDatabaseError(AppBaseError):
    """System failed, details in the log"""


class AppDataError(AppBaseError):
    """The user must chack the input"""


class ScriptError(AppBaseError):
    """Error related to the Python script, any change caussed an issue."""
