create database hospital_management;
use hospital_management;
create table patients (
	patient_id int auto_increment primary key,
    patient_name varchar(50),
    age int,
    phone varchar(10),
    department varchar(50),
    doctor_name varchar(50),
    appointment_date date
);