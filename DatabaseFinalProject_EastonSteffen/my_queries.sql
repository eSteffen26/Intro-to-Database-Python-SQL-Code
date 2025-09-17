-- SQL Queries for Database Final Project
-- Easton Steffen

-- For more indepth notes on each query please refer to the python code. 
-- (I didn't want to move all of that over to this.)

-- turn off safe settings
SET SQL_SAFE_UPDATES = 0;

-- Basic Select
/*
This query selects all books with a quantity greater than 80. 
    This should return...
    
    * Only doing the first 10 rows *

    +--------+---------------------------------------+---------+
    | idBook | Title                                 | Quanity |
    +--------+---------------------------------------+---------+
    | 2      | Mister Johnson                        | 95      |
    +--------+---------------------------------------+---------+
    | 7      | Barbary Coast Gent                    | 83      |
    +--------+---------------------------------------+---------+
    | 8      | Finian's Rainbow                      | 82      |
    +--------+---------------------------------------+---------+
    | 9      | There's a Girl in My Soup             | 90      |
    +--------+---------------------------------------+---------+
    | 11     | Glamorous Life of Sachiko Hanai       | 82      |
    +--------+---------------------------------------+---------+
    | 21     | Fist of the North Star                | 92      |
    +--------+---------------------------------------+---------+
    | 25     | Certified Copy (Copie comforme)       | 80      |
    +--------+---------------------------------------+---------+
    | 31     | 17 Girls (17 filles)                  | 81      |
    +--------+---------------------------------------+---------+
    | 35     | How Do You Write a Joe Schermann Song | 88      |
    +--------+---------------------------------------+---------+
    | 36     | Hard Times                            | 83      |
    +--------+---------------------------------------+---------+
    | ...    | ...                                   | ...     |
    +--------+---------------------------------------+---------+ */
    
select * from book where Quanity >= 80;

-- Join query
/*
This query joins 3 tables to show the name of the publisher for each book.
    This should return...
    
    * Only doing the first 10 rows *

    +------------------------------------------+-----------+
    | Title                                    | Publisher |
    +------------------------------------------+-----------+
    | Beyond Bedlam                            | Brightdog |
    +------------------------------------------+-----------+
    | Problem Child 2                          | Brightdog |
    +------------------------------------------+-----------+
    | Mr. Skeffington                          | Brightdog |
    +------------------------------------------+-----------+
    | Indiana Jones and the Temple of Doom     | Brightdog |
    +------------------------------------------+-----------+
    | Beer Wars                                | Brightdog |
    +------------------------------------------+-----------+
    | Children Shouldn't Play With Dead Things | Brightdog |
    +------------------------------------------+-----------+
    | Material Girls                           | Brightdog |
    +------------------------------------------+-----------+
    | Let's Get Harry                          | Brightdog |
    +------------------------------------------+-----------+
    | Magician                                 | Topdrive  |
    +------------------------------------------+-----------+
    | Loving                                   | Topdrive  |
    +------------------------------------------+-----------+
    | ...                                      | ...       |
    +------------------------------------------+-----------+ */
    
select book.Title, publisher.Name as Publisher
from publisher
left join publisher_has_book
on Publisher_idPublisher = idPublisher
left join book
on Book_idBook = idBook;


-- Subquery
/*
This query gets all books that have a quantity less than the average quantity of each book.
    This should return...
    
    * Only doing the first 10 rows *

    +---------------------------------+---------+
    | Title                           | Quanity |
    +---------------------------------+---------+
    | Magician                        | 39      |
    +---------------------------------+---------+
    | The Shooting                    | 7       |
    +---------------------------------+---------+
    | Beyond Bedlam                   | 28      |
    +---------------------------------+---------+
    | Monkey in Winter                | 31      |
    +---------------------------------+---------+
    | Wild Man Blues                  | 31      |
    +---------------------------------+---------+
    | Steel Dawn                      | 17      |
    +---------------------------------+---------+
    | Fast and the Furious            | 25      |
    +---------------------------------+---------+
    | Cutter's Way                    | 48      |
    +---------------------------------+---------+
    | Endurance: Antarctic Expedition | 35      |
    +---------------------------------+---------+
    | History of Future Folk          | 49      |
    +---------------------------------+---------+
    | ...                             | ...     |
    +---------------------------------+---------+ */

SELECT Title, Quanity
FROM book
WHERE Quanity < 
    (SELECT avg(Quanity)
    FROM Book); 
    
-- Aggreget function & group by
/*
This query get the name of a publisher and number of books each publisher has in the store.
    This should return...
    
    ------------------------------
    | Name        | NumberOfBooks |
    +-------------+---------------+
    | Brightdog   | 8             |
    +-------------+---------------+
    | Topdrive    | 7             |
    +-------------+---------------+
    | Dabtype     | 7             |
    +-------------+---------------+
    | Youspan     | 14            |
    +-------------+---------------+
    | Zoomdog     | 7             |
    +-------------+---------------+
    | Ozu         | 7             |
    +-------------+---------------+
    | Dablist     | 8             |
    +-------------+---------------+
    | Brainsphere | 7             |
    +-------------+---------------+
    | Zoovu       | 8             |
    +-------------+---------------+
    | Rhycero     | 8             |
    +-------------+---------------+
    | BlogXS      | 16            |
    +-------------+---------------+
    | Jaxworks    | 8             |
    +-------------+---------------+
    | Voolia      | 7             |
    +-------------+---------------+
    | Divanoodle  | 8             |
    +-------------+---------------+
    | Skippad     | 7             |
    +-------------+---------------+
    | Kazu        | 8             |
    +-------------+---------------+
    | Gigaclub    | 8             |
    +-------------+---------------+
    | Bubblebox   | 7             |
    +-------------+---------------+ */

select publisher.Name, count(*) AS NumberOfBooks
from publisher
join publisher_has_book
on Publisher_idPublisher = idPublisher
group by publisher.Name;

-- add record to table with user input
/*
This query creates a new person in the "person" table. This person has the ID of 3000, all other values (FirstName, LastName, and PhoneNumber) can be chosen by the user. 
The default values are FirstName: John, LastName: Smith, and PhoneNumber: 1234567890.

    This should return...
    
    +----------+-----------+----------+-------------+
    | idPerson | FirstName | LastName | PhoneNumber |
    +----------+-----------+----------+-------------+
    | 3000     | John      | Smith    | 1234567890  |
    +----------+-----------+----------+-------------+

    or 

    +----------+------------+------------+-------------+
    | idPerson | FirstName  | LastName   | PhoneNumber |
    +----------+------------+------------+-------------+
    | 3000     | YourChoice | YourChoice | YourChoice  |
    +----------+------------+------------+-------------+ */

insert into person (idPerson, FirstName, LastName, PhoneNumber)
values (3000, 'John', 'Smith', 1234567890);

select * from person;

-- remove record from table 
/*
This query deletes the new person we added in "addRecordToTheTableQuery".
    This should return...
    
    Before
    +----------+-----------+----------+-------------+
    | idPerson | FirstName | LastName | PhoneNumber |
    +----------+-----------+----------+-------------+
    | 100      | Giana     | Beeke    | 5422291316  | <--- 2nd Largest ID number
    +----------+-----------+----------+-------------+
    | 3000     | John      | Smith    | 1234567890  | <--- Largest ID number
    +----------+-----------+----------+-------------+

    After
    +----------+------------+------------+-------------+
    | idPerson | FirstName  | LastName   | PhoneNumber |
    +----------+------------+------------+-------------+
    | 100      | Giana      | Beeke      | 5422291316  | <--- Largest ID number
    +----------+------------+------------+-------------+
    Person with ID 3000 is no longer in the table. */

delete from person
where idPerson = 3000; 

select * from person;

-- Update foreign key
/*
This query changes a person's id from 96 to 500. This change is then shown in the table "customer".
    This should return...
    
    Before
    +-----------------+---------------+
    | Person_idPerson | RewardsPoints |
    +-----------------+---------------+
    | 96              | 908           | <--- No one else in the table has 908 rewards points
    +-----------------+---------------+

    After
    +-----------------+---------------+
    | Person_idPerson | RewardsPoints |
    +-----------------+---------------+
    | 500             | 908           | <--- Only person to have 908 rewards points
    +-----------------+---------------+ */

update person
set idPerson = 500
where idPerson = 96;

select * from customer;

-- Undo the update
/*
This query changes a person's id from 500 back to 96. This change is then shown in the table "customer".
    This should return...
    
    Before
    +-----------------+---------------+
    | Person_idPerson | RewardsPoints |
    +-----------------+---------------+
    | 500             | 908           | <--- No one else in the table has 908 rewards points
    +-----------------+---------------+

    After
    +-----------------+---------------+
    | Person_idPerson | RewardsPoints |
    +-----------------+---------------+
    | 96              | 908           | <--- Only person to have 908 rewards points
    +-----------------+---------------+ */

update person
set idPerson = 96
where idPerson = 500;

-- Delete foreign key
/*
This query deletes a person who's ID is 6 from the table "person" and shows the changes in the table "employee".
    This should return...
    
    Before
    +-----------------+--------+
    | Person_idPerson | Salary |
    +-----------------+--------+
    | 6               | 534043 | <--- Smallest ID number
    +-----------------+--------+
    | 9               | 615166 | <--- 2nd Smallest ID number
    +-----------------+--------+

    After
    +-----------------+--------+
    | Person_idPerson | Salary |
    +-----------------+--------+
    | 9               | 615166 | <--- Smallest ID number
    +-----------------+--------+
    Person with ID 6 is no longer in the table. */

delete from person
where idPerson = 6;
select * from employee;

-- Undo the delete
/*
This query add back a person who's ID is 6 from the table "person" and shows the changes in the table "employee".
This does not work because I am not committing any changes to the database. This is here for when I do want to commit changes

    This should return...
    
    Before
    +-----------------+--------+
    | Person_idPerson | Salary |
    +-----------------+--------+
    | 9               | 615166 | <--- Smallest ID number
    +-----------------+--------+

    After
    +-----------------+--------+
    | Person_idPerson | Salary |
    +-----------------+--------+
    | 6               | 534043 | <--- Smallest ID number
    +-----------------+--------+
    | 9               | 615166 | <--- 2nd Smallest ID number
    +-----------------+--------+
    Person with ID 6 is back in the table. */

insert into person(idPerson, FirstName, LastName, PhoneNumber)
values (6, 'Lucian', 'Lodin', 7379660151);
insert into employee(Person_idPerson, Salary)
values (6, 534043);