#Python for SQL queries for Database Final Project
#Easton Steffen

import mysql.connector as mysql

def connect(password_str):
    db = mysql.connect(
        host = "localhost",
        user = "root",
        passwd = password_str,
        database = "mydb"
    )
    return db

def main():
    """ Example of putting everything together."""
    
    ## Connect once to get the db connection
    print("Connecting to the database...")
    password_str = input("Enter password: ")
    db = connect(password_str)

    ## Do queries
    print("")
    print("Hello! Welcome to the database for a bookstore.")
    print("Below is a list of options for what queries you can execute. ")
    print("Enter the number you see at the beginning of the option to select it.")
    print("")
    print("1 - Basic Select Query:")
    print("    This query selects all books with a quantity greater than 80.")
    print("")
    print("2 - Tables Join Query:")
    print("    This query joins 3 tables to show the name of the publisher for each book.")
    print("")
    print("3 - Subquery Query: ")
    print("    This query gets all books that have a quantity less than the average quantity of each book.")
    print("")
    print("4 - Aggregate Function and Group By Clause Query: ")
    print("    This query get the name of a publisher and number of books each publisher has in the store.")
    print("")
    print("5 - Add Record to Table Query: ")
    print("    This query creates a new person in the \"person\" table. This person has the ID of 3000, all other values (FirstName, LastName, and PhoneNumber) can be chosen by the user.")
    print("")
    print("6 - Delete Record From Table Query: ")
    print("    This query deletes the new person we added in \"addRecordToTheTableQuery\"")
    print("")
    print("7 - Foreign Key on Update Query: ")
    print("    This query changes a person's id from 96 to 500. This change is then shown in the table \"customer\"")
    print("")
    print("7.5 - Undo Foreign Key On Update Query: ")
    print("      This query undoes the changes made to the database by executing the foreignKeyOnUpdateQuery function.")
    print("")
    print("8 - Foreign Key on Delete Query: ")
    print("    This query deletes a person who's ID is 6 from the table \"person\" and shows the changes in the table \"employee\"")
    print("")
    print("8.5 - Undo Foreign Key On Delete Query:")
    print("      This query undoes the changes made to the database by executing the foreignKeyOnDeleteQuery function. ")
    print("")
    print("9 - Select Star: ")
    print("    This query returns all rows in a table.")
    print("")
    selection = input("What query would you like to run? ")
    goAgain = "Y"

    while goAgain == "Y" or goAgain == "y":
        if selection == '1':
            basicSelectQuery(db)                       #Works
            print("")
            goAgain = input("Do you want to run another query? Y or N? ")
            if goAgain == "Y" or goAgain == "y":
                selection = input("What query would you like to run? ")
        elif selection == '2':    
            tablesJoinQuery(db)                        #Works
            print("")
            goAgain = input("Do you want to run another query? Y or N? ")
            if goAgain == "Y" or goAgain == "y":
                selection = input("What query would you like to run? ") 
        elif selection == '3':
            subqueryQuery(db)                          #Works
            print("")
            goAgain = input("Do you want to run another query? Y or N? ")
            if goAgain == "Y" or goAgain == "y":
                selection = input("What query would you like to run? ")    
        elif selection == '4':
            aggregateFunctionAndGroupByClauseQuery(db) #Works
            print("")
            goAgain = input("Do you want to run another query? Y or N? ")
            if goAgain == "Y" or goAgain == "y":
                selection = input("What query would you like to run? ")    
        elif selection == '5':
            addRecordToTableQuery(db)                  #Works
            print("")
            goAgain = input("Do you want to run another query? Y or N? ")
            if goAgain == "Y" or goAgain == "y":
                selection = input("What query would you like to run? ")    
        elif selection == '6':
            deleteRecordFromTableQuery(db)             #Works
            print("")
            goAgain = input("Do you want to run another query? Y or N? ")
            if goAgain == "Y" or goAgain == "y":
                selection = input("What query would you like to run? ")       
        elif selection == '7':
            foreignKeyOnUpdateQuery(db)                #Works
            print("")
            goAgain = input("Do you want to run another query? Y or N? ")
            if goAgain == "Y" or goAgain == "y":
                selection = input("What query would you like to run? ")       
        elif selection == '7.5':
            undoForeignKeyOnUpdateQuery(db)            #Works 
            print("")
            goAgain = input("Do you want to run another query? Y or N? ")
            if goAgain == "Y" or goAgain == "y":
                selection = input("What query would you like to run? ")   
        elif selection == '8':
            foreignKeyOnDeleteQuery(db)                #Works
            print("")
            goAgain = input("Do you want to run another query? Y or N? ")
            if goAgain == "Y" or goAgain == "y":
                selection = input("What query would you like to run? ")
        elif selection == '8.5':
            undoForeignKeyOnDeleteQuery(db)            #Works
            print("")
            goAgain = input("Do you want to run another query? Y or N? ")
            if goAgain == "Y" or goAgain == "y":
                selection = input("What query would you like to run? ")   
        elif selection == '9':
            print("I will ask you some questions about the able you want to see if you do not know what you want to see, please leave the field blank.")
            tableName = input("Please enter the name of the table you want to see: ")
            col1Title = input("What is the name of the first column? ")
            col2Title = input("What is the name of the second column? ")
            col3Title = input("What is the name of the third column? ")
            col4Title = input("What is the name of the forth column? ")
            columns = input("How many columns does the table you are selecting have? ")

            if tableName == "":
                tableName = "person"
            if col1Title == "":
                col1Title = "idPerson"
            if col2Title == "":
                col2Title = "FirstName"
            if col3Title == "":
                col3Title = "LastName"
            if col4Title == "":
                col4Title = "PhoneNumber"
            if columns == "":
                columns = 4
            
            selectStar(db, tableName, col1Title, col2Title, col3Title, col4Title, columns)                 #Works 
            print("")
            goAgain = input("Do you want to run another query? Y or N? ")
            if goAgain == "Y" or "y":
                selection = input("What query would you like to run? ")
        else: 
            selection = input("That is not a valid option. Please enter a valid number: ")
    print("")
    print("Thank you for using the bookstore database. Have a good day! :)")   
  
# -------------------------------------- My Queries --------------------------------------

def basicSelectQuery(db): #This query selects all books with a quantity greater than 80. 
    #This should return...
    '''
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
    +--------+---------------------------------------+---------+
    
    '''

    cursor = db.cursor() #Open a temporary connection to database

    query = "select * from book where Quanity >= 80;"
    #select * ------------> Select all rows
    #from book -----------> Select from the table 'book'
    #where Quanity >= 80; > Get all books that have a quantity of 80 or more. 
    #                       Also please ignore that I spelled quantity wrong. 

    cursor.execute(query) #Execute query
    records = cursor.fetchall() #Get the results of the query

    printTable(records, "idBook", "Title", "Quanity", "", 3) #Prints a formatted table to show result 
    #                                                         of query.

    db.commit() #Commits changes to the database
    cursor.close() #Close the temporary connection to database
    return None

def tablesJoinQuery(db): #This query joins 3 tables to show the name of the publisher for each book.
    #This should return...
    '''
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
    +------------------------------------------+-----------+
    '''

    cursor = db.cursor() #Open a temporary connection to database

    query = "select book.Title, publisher.Name as Publisher from publisher left join publisher_has_book on Publisher_idPublisher = idPublisher left join book on Book_idBook = idBook;"
    # select book.Title, publisher.Name ------> This selects the title of a book and the name of the 
    #                                           publisher
    # from publisher -------------------------> Pick publisher table to start join on
    # left join publisher_has_book -----------> Join publisher table with publisher_has_book
    # on Publisher_idPublisher = idPublisher -> Join the 2 tables so that the publisher ID matches 
    # left join book -------------------------> Now join the book table to what we have made already
    # on Book_idBook = idBook; ---------------> Join the tables so that book ID matches

    cursor.execute(query) #Execute query
    records = cursor.fetchall() #Get the results of the query

    printTable(records, "Title", "Publisher", "", "", 2) #Prints formatted table to show results of 
    #                                                     query

    db.commit() #Commits changes to the database
    cursor.close() #Close the temporary connection to database
    return None

def subqueryQuery(db): #This query gets all books that have a quantity less than the average quantity of each book.
    #This should return...
    '''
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
    +---------------------------------+---------+
    '''

    cursor = db.cursor() #Open a temporary connection to database

    query = "SELECT Title, Quanity FROM book WHERE Quanity < (SELECT avg(Quanity) FROM Book); "
    #SELECT Title, Quanity ---> Selects the quantity and title 
    #FROM book ---------------> From the book table
    #WHERE Quanity < ---------> Select the books that have a quantity less than the average quantity 
    #                           of books
    #    (SELECT avg(Quanity) > Get the average quantity of books
    #    FROM Book); ---------> from the book table

    cursor.execute(query) #Execute query
    records = cursor.fetchall() #Get the results of the query

    printTable(records, "Title", "Quanity", "", "", 2) #Prints formatted table to show results of query

    db.commit() #Commits changes to the database
    cursor.close() #Close the temporary connection to database
    return None

def aggregateFunctionAndGroupByClauseQuery(db): #This query get the name of a publisher and number of books each publisher has in the store.
    #This should return...
    '''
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
    +-------------+---------------+
    '''

    cursor = db.cursor() #Open a temporary connection to database

    query = "select publisher.Name, count(*) AS NumberOfBooks from publisher join publisher_has_book on Publisher_idPublisher = idPublisher group by publisher.Name;"
    #select publisher.Name, count(*) AS NumberOfBooks > Get the name of the publisher and count how 
    #                                                   many books are associated with each 
    #                                                   publisher. Rename the count to "NumberOfBooks" 
    #                                                   so it looks better when shown to user.
    #from publisher ----------------------------------> Select form the publisher table
    #join publisher_has_book -------------------------> Combines the Publisher table and the    
    #                                                   publisher_has_book table
    #on Publisher_idPublisher = idPublisher ----------> Join so Publisher_idPublisher is the same as 
    #                                                   idPublisher
    #group by publisher.Name; ------------------------> Group the table so each publisher has a number 
    #                                                   next to them representing how many books that 
    #                                                   publisher has in the database.

    cursor.execute(query) #Execute query
    records = cursor.fetchall() #Get the results of the query

    printTable(records, "Name", "NumberOfBooks", "", "", 2) #Prints formatted table to show results of 
    #                                                        query

    db.commit() #Commits changes to the database
    cursor.close() #Close the temporary connection to database
    return None

def addRecordToTableQuery(db): #This query creates a new person in the "person" table. This person has the ID of 3000, all other values (FirstName, LastName, and PhoneNumber) can be chosen by the user. 

    #The default values are FirstName: John, LastName: Smith, and PhoneNumber: 1234567890.

    #This should return...
    '''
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
    +----------+------------+------------+-------------+
    '''

    cursor = db.cursor() #Open a temporary connection to database

    print("You will be asked to input a first name, last name and phone number. If you do not want to input your own values just leave the fields blank and default values will be put in instead.")
    print("The default values are FirstName: John, LastName: Smith, and PhoneNumber: 1234567890.")
    print("")

    firstName   = input("Please enter a first name: ")
    lastName    = input("Please enter a last name: ")
    phoneNumber = input("Please enter a phone number: ")

    if firstName == "":                 #Checks if field was left blank
        firstName = 'John'              #If field was left blank, sets the first name to be John
    if lastName == "":                  #Checks if field was left blank
        lastName = 'Smith'              #If field was left blank, sets the last name to be Smith
    if phoneNumber == "":               #Checks if field was left blank
        phoneNumber = int(1234567890)   #If field was left blank, sets the phone number to be 123456789

    query = "insert into person (idPerson, FirstName, LastName, PhoneNumber) values (3000, %s, %s, %s);"
    #insert into person (idPerson, FirstName, LastName, PhoneNumber) -> Tells the table what columns   
    #                                                                   will be filled with new 
    #                                                                   information
    #values (3000, 'John', 'Smith', 1234567890); ---------------------> The values that will be filled 
    #                                                                   into the new row. 
    #
    #select * from person; -------------------------------------------> Pulls up the whole table so we 
    #                                                                   can see the new addition

    data = (firstName, lastName, int(phoneNumber)) #Replaces the placeholders with the needed data. 
    #                                               Note that ID does not have a placeholder. The ID 
    #                                               has a set value it must be to demonstrate these    
    #                                               functions.

    cursor.execute(query,data) #Execute query

    selectStar(db, "person", "idPerson", "FirstName", "LastName", "PhoneNumber", 4) #Runs a function to 
    #                                                                                get all rows of 
    #                                                                                the "person" table

    db.commit() #Commits changes to the database
    cursor.close() #Close the temporary connection to database
    return None

def deleteRecordFromTableQuery(db): #This query deletes the new person we added in "addRecordToTheTableQuery".
    #This should return...
    '''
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
    Person with ID 3000 is no longer in the table.
    '''

    cursor = db.cursor() #Open a temporary connection to database

    query = "delete from person where idPerson = 3000;"
    #delete from person ------> Tells the table "person" that a row is about to be removed
    #where idPerson = 3000; --> Tells the table to delete the row where the idPerson is 3000
    #
    #select * from person; ---> Pulls up the whole table so we can see the new addition

    cursor.execute(query) #Execute query
    records = cursor.fetchall() #Get the results of the query

    for record in records: #Go though each line of the result
        print(record) #Print the results for user to see

    selectStar(db, "person", "idPerson", "FirstName", "LastName", "PhoneNumber", 4) #Runs a function to 
    #                                                                                get all rows of 
    #                                                                                the "person" table

    db.commit() #Commits changes to the database
    cursor.close() #Close the temporary connection to database
    return None

def foreignKeyOnUpdateQuery(db): #This query changes a person's id from 96 to 500. This change is then shown in the table "customer".
    #This should return...
    '''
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
    +-----------------+---------------+
    '''

    cursor = db.cursor() #Open a temporary connection to database

    query = "update person set idPerson = 500 where idPerson = 96;"
    #update person -----------> Tells the table "person" it is going to change a value in an 
    #                           existing row
    #set idPerson = 500 ------> Tells the table to change the ID of a person to 500
    #where idPerson = 96; ----> Tells the table to make this change in the row where the ID 
    #                           is currently 96
    #
    #select * from customer; -> Pulls up the table "customer" so we can see the change

    cursor.execute(query) #Execute query

    selectStar(db, "customer", "Person_idPerson", "RewardsPoints", "", "", 2) #Runs a query to get all 
    #                                                                          rows of the "customer"   
    #                                                                          table

    db.commit() #Commits changes to the database
    cursor.close() #Close the temporary connection to database
    return None

def undoForeignKeyOnUpdateQuery(db): #This query changes a person's id from 500 back to 96. This change is then shown in the table "customer".
    #This should return...
    '''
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
    +-----------------+---------------+
    '''

    cursor = db.cursor() #Open a temporary connection to database

    query = "update person set idPerson = 96 where idPerson = 500;"
    #update person -----------> Tells the table "person" it is going to change a value in an 
    #                           existing row
    #set idPerson = 96 -------> Tells the table to change the ID of a person to 96
    #where idPerson = 500; ---> Tells the table to make this change in the row where the ID 
    #                           is currently 500
    #
    #select * from customer; -> Pulls up the table "customer" so we can see the change

    cursor.execute(query) #Execute query

    selectStar(db, "customer", "Person_idPerson", "RewardsPoints", "", "", 2) #Runs a query to get all 
    #                                                                          rows of the "customer"   
    #                                                                          table

    db.commit() #Commits changes to the database
    cursor.close() #Close the temporary connection to database
    return None

def foreignKeyOnDeleteQuery(db): #This query deletes a person who's ID is 6 from the table "person" and shows the changes in the table "employee".
    #This should return...
    '''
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
    Person with ID 6 is no longer in the table.
    '''

    cursor = db.cursor() #Open a temporary connection to database

    query = "delete from person where idPerson = 6;"
    #delete from person ------> Tells the table "person" it is going to delete a row
    #where idPerson = 6; -----> Tells the table to delete the row with person's ID being 6
    #
    #select * from employee; -> Pulls up the whole "employee" table so we can see the change

    cursor.execute(query) #Execute query

    selectStar(db, "employee", "Person_idPerson", "Salary", "", "", 2) #Runs a query to get all rows of 
    #                                                                   the "employee" table
    

    db.commit() #Commits changes to the database
    cursor.close() #Close the temporary connection to database
    return None

def undoForeignKeyOnDeleteQuery(db): #This query add back a person who's ID is 6 from the table "person" and shows the changes in the table "employee".

    #This does not work because I am not committing any changes to the database. This is here for when I do want to commit changes

    #This should return...
    '''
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
    Person with ID 6 is back in the table.
    '''

    cursor = db.cursor() #Open a temporary connection to database

    query = "insert into person(idPerson, FirstName, LastName, PhoneNumber) values (6, 'Lucian', 'Lodin', 7379660151);"
    #insert into person(idPerson, FirstName, LastName, PhoneNumber) --> Tells the table which columns  
    #                                                                   will be filled with information
    #values (6, 'Lucian', 'Lodin', 7379660151); ----------------------> These are the values that will 
    #                                                                   be inserted into the new row

    cursor.execute(query) #Execute query

    query = "insert into employee(Person_idPerson, Salary) values (6, 534043);"
    #insert into employee(Person_idPerson, Salary) -------------------> Tells the table which columns  
    #                                                                   will be filled with information
    #values (6, 534043); ---------------------------------------------> These are the values that will 
    #                                                                   be inserted into the new row

    cursor.execute(query) #Execute query

    selectStar(db, "employee", "Person_idPerson", "Salary", "", "", 2) #Runs a query to get all rows of 
    #                                                                   the "employee" table

    #select * from employee; -----------------------------------------> Pulls up the whole "employee" 
    #                                                                   table so we can see the change

    db.commit() #Commits changes to the database
    cursor.close() #Close the temporary connection to database
    return None

def selectStar(db, tableName, col1Title, col2Title, col3Title, col4Title, columns): #This query returns all rows in a table.
    #This should return all rows is a table.
    
    cursor = db.cursor() #Open a temporary connection to database

    query = "Select * from " + tableName 
    #Select * --------> selects all rows in a table
    #From tableName --> the table we are selecting from is whatever the variable "tableName" is

    cursor.execute(query) #Execute query
    records = cursor.fetchall() #Get the results of the query

    printTable(records, col1Title, col2Title, col3Title, col4Title, columns) #Print a formatted table

    cursor.close() #Close the temporary connection to database
    return 

def printTable(records, col1Title, col2Title, col3Title, col4Title, columns):

    item1MaxLength = 0 #Sets the max length of any item in this column to 0
    item2MaxLength = 0 #Sets the max length of any item in this column to 0
    item3MaxLength = 0 #Sets the max length of any item in this column to 0
    item4MaxLength = 0 #Sets the max length of any item in this column to 0
    dash = "-" #Used to make lines of table
    space = " " #Used to add spaces to items in cells of the table

    for record in records: #Gets the max length of each section
        if columns >= 1:                                #If the number of columns in request is 2 or 
        #                                                more...
            recStr = record[0]                          #Turns the 1st item in the tuple into a string
            recLength = len(str(recStr))                #Gets the number or characters in the 1st item
            if recLength > item1MaxLength:              #If the length of item is bigger than what the 
            #                                            max length is set for..
                item1MaxLength = recLength              #Change the max length for item 1 to be what
            #                                            length of the current item looking at is

            if columns >= 2:                            #If the number of columns in request is 2 or 
            #                                            more...
                recStr = record[1]                      #Turns the 2nd item in the tuple into a string
                recLength = len(str(recStr))            #Gets the number or characters in the 2nd item
                if recLength > item2MaxLength:          #If the length of item is bigger than what the 
                #                                        max length is set for..
                    item2MaxLength = recLength          #Change the max length for item 2 to be what
                #                                        length of the current item looking at is

                if columns >= 3:                        #If the number of columns in request is 3 or 
                #                                        more...
                    recStr = record[2]                  #Turns the 3rd item in the tuple into a string
                    recLength = len(str(recStr))        #Gets the number or characters in the 3rd item
                    if recLength > item3MaxLength:      #If the length of item is bigger than what the 
                    #                                    max length is set for..
                        item3MaxLength = recLength      #Change the max length for item 3 to be what
                    #                                    length of the current item looking at is

                    if columns == 4:                    #If the number of columns in request is 4...
                        recStr = record[3]              #Turns the 4th item in the tuple into a string
                        recLength = len(str(recStr))    #Gets the number or characters in the 4th item
                        if recLength > item4MaxLength:  #If the length of item is bigger than what the 
                        #                                max length is set for..
                            item4MaxLength = recLength  #Change the max length for item 4 to be what
                        #                                length of the current item looking at is

    col1TitleLen = len(col1Title) #Turn the title of column 1 into a integer that represents how many 
    #                              characters long it is
    col2TitleLen = len(col2Title) #Turn the title of column 2 into a integer that represents how many 
    #                              characters long it is
    col3TitleLen = len(col3Title) #Turn the title of column 3 into a integer that represents how many 
    #                              characters long it is
    col4TitleLen = len(col4Title) #Turn the title of column 4 into a integer that represents how many 
    #                              characters long it is

    if col1TitleLen > item1MaxLength:       #If the length of the column title is larger than the max 
    #                                        length of any item in that column then...
        item1MaxLength = col1TitleLen + 2   #Change the max length of that column to be the length of 
    #                                        the title plus 2(for the spaces on either side of it)
    else:                                   #Otherwise...
        item1MaxLength = item1MaxLength + 2 #Change the max length to be 2(for the spaces on either 
    #                                        side of it) bigger than what it is.

    if col2TitleLen > item2MaxLength:       #If the length of the column title is larger than the max 
    #                                        length of any item in that column then...
        item2MaxLength = col2TitleLen + 2   #Change the max length of that column to be the length of 
    #                                        the title plus 2(for the spaces on either side of it)
    else:                                   #Otherwise...
        item2MaxLength = item2MaxLength + 2 #Change the max length to be 2(for the spaces on either 
    #                                        side of it) bigger than what it is.

    if col3TitleLen > item3MaxLength:       #If the length of the column title is larger than the max 
    #                                        length of any item in that column then...
        item3MaxLength = col3TitleLen + 2   #Change the max length of that column to be the length of 
    #                                        the title plus 2(for the spaces on either side of it)
    else:                                   #Otherwise...
        item3MaxLength = item3MaxLength + 2 #Change the max length to be 2(for the spaces on either 
    #                                        side of it) bigger than what it is.

    if col4TitleLen > item4MaxLength:       #If the length of the column title is larger than the max 
    #                                        length of any item in that column then...
        item4MaxLength = col4TitleLen + 2   #Change the max length of that column to be the length of 
    #                                        the title plus 2(for the spaces on either side of it)
    else:                                   #Otherwise...
        item4MaxLength = item4MaxLength + 2 #Change the max length to be 2(for the spaces on either 
    #                                        side of it) bigger than what it is.

    #Print the results for user to see
    if columns == 1: #If there is only one column...
        spacesToAddTitle1 = item1MaxLength - 2 - col1TitleLen #This calculates how many spaces to add 
        #                                                      to the title so all lines line up.
        print("+" + dash*item1MaxLength + "+") #This makes the horizontal lines of the table by 
        #                                       repeating the dash( - ) the same number of times as the 
        #                                       max length of the column. 
        print("| " + col1Title + space*spacesToAddTitle1 + " |") #Makes the cells that hold the column 
        #                                                         headings by adding th vertical line 
        #                                                         with a space then add the title 
        #                                                         followed by the number of spaces  
        #                                                         needed to add to make the next   
        #                                                         vertical line line up with the other  
        #                                                         rows.
        print("+" + dash*item1MaxLength + "+")
        
        for record in records: #Go though each line of the result
            recStr0 = record[0] #Get the number of characters in the item to get the length or it
            spacesToAdd0 = item1MaxLength - 2 - len(str(recStr0)) #take the max length and subtract the 
            #                                                      length of the item and then subtract 
            #                                                      2 for the spaces by vertical lines.
            
            print("| " + str(recStr0) + space*spacesToAdd0 +  " |") #Make the row with the item and 
            #                                                        spaces needed to make all rows the 
            #                                                        same length.
            
            print("+"+ dash*item1MaxLength + "+") #Make the line between rows. 

    elif columns == 2:
        spacesToAddTitle1 = item1MaxLength - 2 - col1TitleLen #This calculates how many spaces to add 
        #                                                      to the title so all lines line up.
        spacesToAddTitle2 = item2MaxLength - 2 - col2TitleLen #Same idea as the one above but for the 
        #                                                      2nd item in the tuple.

        print("+"+ dash*item1MaxLength + "+" + dash*item2MaxLength + "+")
        # ^ This makes the horizontal lines of the table by repeating the dash ( - ) the same number of 
        # | times as the max length of the column. 

        print("| "+ col1Title + space*spacesToAddTitle1 + " | " + col2Title + space*spacesToAddTitle2 + " |")
        # ^ This makes the horizontal lines of the table by repeating the dash ( - ) the same number of 
        # | times as the max length of the column. 

        print("+"+ dash*item1MaxLength + "+" + dash*item2MaxLength + "+") #Make the line between rows. 

        for record in records: #Go though each line of the result
            recStr0 = record[0] #Get the number of characters in the item to get the length or it
            spacesToAdd0 = item1MaxLength - 2 - len(str(recStr0)) #take the max length and subtract the 
            #                                                      length of the item and then subtract 
            #                                                      2 for the spaces by vertical lines.
            recStr1 = record[1] #Same idea as one above but for the 2nd item in the tuple
            spacesToAdd1 = item2MaxLength - 2 - len(str(recStr1)) #Same idea as one above but for 2nd 
            #                                                      item in tuple

            print("| " + str(recStr0) + space*spacesToAdd0 + " | " + str(recStr1) + space*spacesToAdd1 +  " |")  
            # ^ Make the row with the items and spaces needed to make all rows the same length.
            # | 

            print("+"+ dash*item1MaxLength + "+" + dash*item2MaxLength + "+") #Make the line between rows.

    elif columns == 3:
        spacesToAddTitle1 = item1MaxLength - 2 - col1TitleLen #This calculates how many spaces to add 
        #                                                      to the title so all lines line up.
        spacesToAddTitle2 = item2MaxLength - 2 - col2TitleLen #Same idea as the one above but for the 
        #                                                      2nd item in the tuple.
        spacesToAddTitle3 = item3MaxLength - 2 - col3TitleLen #Same idea as the ones above but for the 
        #                                                      3rd item in the tuple.


        print("+"+ dash*item1MaxLength + "+" + dash*item2MaxLength + "+" + dash*item3MaxLength + "+")
        # ^ This makes the horizontal lines of the table by repeating the dash ( - ) the same number of 
        # | times as the max length of the column. 

        print("| "+ col1Title + space*spacesToAddTitle1 + " | " + col2Title + space*spacesToAddTitle2 + " | " + col3Title + space*spacesToAddTitle3 + " |")
        # ^ Makes the cells that hold the column headings by adding th vertical line with a space then 
        # | add the title followed by the number of spaces needed to add to make the next vertical line 
        # | line up with the other rows.

        print("+"+ dash*item1MaxLength + "+" + dash*item2MaxLength + "+" + dash*item3MaxLength + "+")
        # ^ Make the line between rows. 
        # | 

        for record in records: #Go though each line of the result
            recStr0 = record[0] #Get the number of characters in the item to get the length or it
            spacesToAdd0 = item1MaxLength - 2 - len(str(recStr0)) #take the max length and subtract the 
            #                                                      length of the item and then subtract 
            #                                                      2 for the spaces by vertical lines.
            recStr1 = record[1] #Same idea as one above but for the 2nd item in the tuple
            spacesToAdd1 = item2MaxLength - 2 - len(str(recStr1)) #Same idea as one above but for 2nd 
            #                                                      item in tuple
            recStr2 = record[2] #Same idea as ones above but for the 3rd item in the tuple
            spacesToAdd2 = item3MaxLength - 2 - len(str(recStr2)) #Same idea as ones above but for 3rd 
            #                                                      item in tuple

            print("| " + str(recStr0) + space*spacesToAdd0 + " | " + str(recStr1) + space*spacesToAdd1 + " | " + str(recStr2) + space*spacesToAdd2 + " |")
            # ^ Make the row with the items and spaces needed to make all rows the same length.
            # | 

            print("+"+ dash*item1MaxLength + "+" + dash*item2MaxLength + "+" + dash*item3MaxLength + "+")
            # ^ Make the line between rows. 
            # | 

    elif columns == 4:
        spacesToAddTitle1 = item1MaxLength - 2 - col1TitleLen #This calculates how many spaces to add 
        #                                                      to the title so all lines line up.
        spacesToAddTitle2 = item2MaxLength - 2 - col2TitleLen #Same idea as the one above but for the 
        #                                                      2nd item in the tuple.
        spacesToAddTitle3 = item3MaxLength - 2 - col3TitleLen #Same idea as the ones above but for the 
        #                                                      3rd item in the tuple.
        spacesToAddTitle4 = item4MaxLength - 2 - col4TitleLen #Same idea as the ones above but for the 
        #                                                      4th item in the tuple.

        print("+"+ dash*item1MaxLength + "+" + dash*item2MaxLength + "+" + dash*item3MaxLength + "+" + dash*item4MaxLength + "+") 
        # ^ This makes the horizontal lines of the table by repeating the dash ( - ) the same number of 
        # | times as the max length of the column. 

        print("| "+ col1Title + space*spacesToAddTitle1 + " | " + col2Title + space*spacesToAddTitle2 + " | " + col3Title + space*spacesToAddTitle3 + " | " + col4Title + space*spacesToAddTitle4 + " |")
        # ^ Makes the cells that hold the column headings by adding th vertical line with a space then 
        # | add the title followed by the number of spaces needed to add to make the next vertical line 
        # | line up with the other rows.

        print("+"+ dash*item1MaxLength + "+" + dash*item2MaxLength + "+" + dash*item3MaxLength + "+" + dash*item4MaxLength + "+")  
        # ^ Make the line between rows. 
        # | 

        for record in records: #Go though each line of the result
            recStr0 = record[0] #Get the number of characters in the item to get the length or it
            spacesToAdd0 = item1MaxLength - 2 - len(str(recStr0)) #take the max length and subtract the 
            #                                                      length of the item and then subtract 
            #                                                      2 for the spaces by vertical lines.
            recStr1 = record[1] #Same idea as one above but for the 2nd item in the tuple
            spacesToAdd1 = item2MaxLength - 2 - len(str(recStr1)) #Same idea as one above but for 2nd 
            #                                                      item in tuple
            recStr2 = record[2] #Same idea as ones above but for the 3rd item in the tuple
            spacesToAdd2 = item3MaxLength - 2 - len(str(recStr2)) #Same idea as ones above but for 3rd 
            #                                                      item in tuple
            recStr3 = record[3] #Same idea as ones above but for the 4th item in the tuple
            spacesToAdd3 = item4MaxLength - 2 - len(str(recStr3)) #Same idea as ones above but for 4th 
            #                                                      item in tuple
            
            print("| " + str(recStr0) + space*spacesToAdd0 + " | " + str(recStr1) + space*spacesToAdd1 + " | " + str(recStr2) + space*spacesToAdd2 + " | " + str(recStr3) + space*spacesToAdd3 +" |")
            # ^ Make the row with the items and spaces needed to make all rows the same length.
            # | 

            print("+"+ dash*item1MaxLength + "+" + dash*item2MaxLength + "+" + dash*item3MaxLength + "+" + dash*item4MaxLength + "+")
            # ^ Make the line between rows. 
            # | 

def base(db): #This was used as my base for creating the functions. Prevented me from having to copy and paste a bunch of little things. 
    #This should return...
    
    cursor = db.cursor() #Open a temporary connection to database

    query = ""

    cursor.execute(query) #Execute query
    records = cursor.fetchall() #Get the results of the query

    for record in records: #Go though each line of the result
        print(record) #Print the results for user to see

    cursor.close() #Close the temporary connection to database
    return None

main()