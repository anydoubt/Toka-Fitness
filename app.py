"""
the process=
1) user fills in the form
2) when the form is submitted Js gathers the values and sends them to the Flask backend using fetch()
3) Flask receives the data
4) Flask inserts the dadta into the database
5) Flask sends a responce back
6) Js handles the responce (the frontend receives the success message)

http://127.0.0.1:5000
127.0.0.1 = your own computer, aka the localhost
5000 = the port number Flask uses by defauly
http:// = tells the browser its a website

So when Flask is running and you visit the link above, you're basically opening your Flask website on your own computer,
nobody else can see it unless you deploy it online

terminal-
python app.py
click the link

if flask isnt installed type
pip install flask
or
py -m install flask



"""

#imports the Flask class from the Flask library so that i can create a web app
#render_template allows each webpage to actually show up
# request accesses data sent by the browser
from flask import Flask, render_template, request
import sqlite3

#creates the Flask app and stores it in a variable called app
app = Flask(__name__)

#creates a route. / means the homepage of the website
#this is a decorator, they always go above the function they affect
@app.route("/")
#creates a function called home() that runs when someone visits /
def homePage():
    #sends this message back to the browser
    return render_template("toka_fitness_homepage.html")


@app.route("/memberships")
def membershipPage():
    return render_template("toka_fitness_membership_page.html")


@app.route("/classes")
def classesPage():
    return render_template("toka_fitness_classes_page.html")


@app.route("/trainers")
def trainersPage():
    return render_template("toka_fitness_trainers_page.html")


@app.route("/contact")
def contactPage():
    return render_template("toka_fitness_contact_page.html")

#this route is for testing that the database connects to the membership database
@app.route("/testdb")
def testdb():
    conn = sqlite3.connect("tokaFitness_membershipData.db") #conn actually connects them
    conn.close() #i guess this closes the connection
    return "Database connected successfully" #then this message is returned to show that the connection has been successful

@app.route("/create_account", methods=['POST']) #so post sends information, so details arent sent to create the account
def create_account():
    print("CREATE ACCOUNT ROUTE REACHED")
    #this connects this route to the database
    conn = sqlite3.connect("tokaFitness_membershipData.db")
    cursor = conn.cursor()

    #when someone submits a form, flask gets the values
    forename = request.form["forename"] #ig you're requesting the form for creating an account or smt
    #request lets you access data sent from the browser
    surname = request.form["surname"]
    email = request.form["email"]
    phoneNumber = request.form["phoneNumber"]
    password = request.form["password"]

    #so the database code is seperate right, all i do i just execute teh cursor,
    # the cursor is like a hand that reaches into the database based on the instructions you give it

    #Database = the filing cabinet containing all the data.
    #Connection (conn) = opens the filing cabinet.
    #Cursor (cursor) = your hand that reaches into the filing cabinet.
    #cursor.execute() = telling your hand what to do.

    #cursor.execute("SELECT * FROM MEMBER") is like telling cursor to go into the database and get all the records from Members
    #in flask you're not creating the db again, you're just using cursor to interact with it

    cursor.execute(
        "INSERT INTO member_details(Member_Forename,Member_Surname, Member_Email, Member_Phone_Number, Member_Password) VALUES (?,?,?,?,?)", (forename, surname, email, phoneNumber, password))
    #so the python variable is forename, cursor replaces ? which is a placeholder to what the user typed

    conn.commit()#i guess this pushes the changes to the database
    conn.close()#this closes the connection after inserting the data
    return "Account successfully created."#temporary return so flask has something to show

#checks whether this file is being run directly
if __name__ == "__main__":
    #starts the flask server
    #debug=True automatically reloads the server when you save changes and shows detailed error messages
    app.run(debug=True)