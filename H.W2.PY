

books = [
    {"name": "Python Crash Course", "isbn": "9781593276034", "author": "Eric Matthes", "year": 2015},
    {"name": "Automate the Boring Stuff with Python", "isbn": "9781593275990", "author": "Al Sweigart", "year": 2015},
    {"name": "Fluent Python", "isbn": "9781491946008", "author": "Luciano Ramalho", "year": 2015},
    {"name": "Learning Python", "isbn": "9781449355739", "author": "Mark Lutz", "year": 2013},
    {"name": "Python Tricks", "isbn": "9781775093305", "author": "Dan Bader", "year": 2017},
    {"name": "Effective Python", "isbn": "9780134034287", "author": "Brett Slatkin", "year": 2015},
    {"name": "Head-First Python", "isbn": "9781491919538", "author": "Paul Barry", "year": 2016},
    {"name": "Think Python", "isbn": "9781491939369", "author": "Allen B. Downey", "year": 2015},
    {"name": "Programming Python", "isbn": "9780596158101", "author": "Mark Lutz", "year": 2010},
    {"name": "Python for Data Analysis", "isbn": "9781491957660", "author": "Wes McKinney", "year": 2017},
    {"name": "Deep Learning with Python", "isbn": "9781617294433", "author": "François Chollet", "year": 2017},
    {"name": "Introduction to Machine Learning with Python", "isbn": "9781449369415", "author": "Andreas Müller", "year": 2016},
    {"name": "Data Science from Scratch", "isbn": "9781492041139", "author": "Joel Grus", "year": 2019},
    {"name": "Black Hat Python", "isbn": "9781593275907", "author": "Justin Seitz", "year": 2014},
    {"name": "Gray Hat Python", "isbn": "9781593271923", "author": "Justin Seitz", "year": 2009},
    {"name": "Violent Python", "isbn": "9781597499576", "author": "TJ O'Connor", "year": 2012},
    {"name": "Beginning Python", "isbn": "9781119095112", "author": "Magnus Lie Hetland", "year": 2017},
    {"name": "Python Programming for the Absolute Beginner", "isbn": "9781435455009", "author": "Michael Dawson", "year": 2010},
    {"name": "Mastering Python", "isbn": "9781784396992", "author": "Rick van Hattem", "year": 2016},
    {"name": "Python Cookbook", "isbn": "9781449340377", "author": "David Beazley", "year": 2013}
]


search_word = input("Write the name of the book or part of it: ")

found = False
for book in books:
    if search_word.lower() in book["name"].lower():
        print("✅ Book found:")
        print(f"name: {book['name']}")
        print(f"author: {book['author']}")
        print(f"year: {book['year']}")
        print(f"ISBN: {book['isbn']}\n")
        found = True

if not found:
 print("❌ No book found")
