USE master;
GO

CREATE DATABASE FakerDB
ON PRIMARY (
    NAME = FakerDB_Data,
    FILENAME = 'C:\Users\leonw\OneDrive\Desktop\Projects\sql_faker_data\FakerDB_Data.mdf',
    SIZE = 10MB,
    MAXSIZE = 100MB,
    FILEGROWTH = 5MB
)
LOG ON (
    NAME = FakerDB_Log,
    FILENAME = 'C:\Users\leonw\OneDrive\Desktop\Projects\sql_faker_data\FakerDB_Log.ldf',
    SIZE = 5MB,
    MAXSIZE = 50MB,
    FILEGROWTH = 5MB
);
GO