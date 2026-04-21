drop database empresa;
create database empresa;
use empresa;

create table departamentos(
id_area int auto_increment primary key,
area varchar(50) not null
);

create table empleados(
id int auto_increment primary key,
documento varchar(50) unique not null,
nombre varchar(50) not null,
apellido varchar(50) not null,
cargo varchar(50) not null,
salariobase decimal(10,2) not null,
horasextras int,
bonificacion decimal(10,2),
salud decimal(10,2),
pension decimal(10,2),
salarioneto decimal(10,2),
id_dep int,
foreign key (id_dep)references departamentos(id_area)
);

create table usuarios(
id_usu int auto_increment primary  key NOT NULL,
usuario varchar(50) NOT NULL,
password varchar(255) NOT NULL,
rol varchar(255) NOT NULL,
documento varchar(20) NOT NULL);

