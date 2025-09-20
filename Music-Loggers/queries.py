import sqlite3
import os
import datetime
import time
from tabulate import tabulate

#Global variables
global username
global usertype
db_filename = "musiclogger.db"
conn = sqlite3.connect(db_filename)
cursor = conn.cursor()

def clear_terminal():
    time.sleep(.65)
    os.system('cls')

def login_menu():
    #Establishing necessary variables and welcome message
    option = ''
    
    while(option != '0'):
        clear_terminal()
        print("Welcome to MusicLoggers!")
        print("\nChoose an option:\n(Enter the number next to the option to select it)\n")
        option = input("0) Quit\n1) Login to your Account\n2) Create an Account\n")

        match(option):
            case '0':
                clear_terminal()
            #Option to access the login menu
            case '1': 
                login_as()
            #Option to access the menu to create a new account
            case '2': 
                create_user()
            #Watches for any invalid inputs
            case _: 
                print("Invalid Input!")

def main_menu():
    #Establishing necessary variables
    global usertype
    option = ''

    #Keeps the menu up as long as the user has not selected to log out
    while(option != '0'):
        clear_terminal()
        print("\nChoose an option:\n(Enter the number next to the option to select it)\n")
        match(usertype):
            #Regular user menu screen
            case 1:
                option = input("0) Log Out\n1) My Profile\n2) Lookup Menu\n3) Add Menu\n4) Edit Menu\n5) Deletion Menu\n")
                match(option):
                    #Logs user out of their account
                    case '0':
                        return
                    case '1':
                        profile_menu()
                    case '2':
                        lookup_menu()
                    case '3':
                        add_menu()
                    case '4':
                        edit_menu()
                    case '5':
                        deletion_menu()
                    case _:
                        print("Invalid Input!")
            case 2:
                option = input("0) Log Out\n1) My Profile\n2) Lookup Menu\n3) Add Menu\n4) Edit Menu\n5) Deletion Menu\n")
                match(option):
                    #Logs user out of their account
                    case '0':
                        return
                    case '1':
                        profile_menu()
                    case '2':
                        lookup_menu()
                    case '3':
                        add_menu()
                    case '4':
                        edit_menu()
                    case '5':
                        deletion_menu()
                    case _:
                        print("Invalid Input!")
            case 3:
                option = input("0) Log Out\n1) My Profile\n2) Lookup Menu\n3) Add Menu\n4) Edit Menu\n5) Deletion Menu\n")
                match(option):
                    #Logs user out of their account
                    case '0':
                        return
                    case '1':
                        profile_menu()
                    case '2':
                        lookup_menu()
                    case '3':
                        add_menu()
                    case '4':
                        edit_menu()
                    case '5':
                        deletion_menu()
                    case _:
                        print("Invalid Input!")

def login_as():
    #Establishing necessary variables
    logged_in = False
    global username
    global usertype
    user_name = ''
    password = ''
    

    while(logged_in == False):
        clear_terminal()        
        print("\n(Enter '0' to go back to the login menu)")
        user_name = input("Enter your username:\n")

        #Checking if user wants to go back to login menu
        if(user_name == '0'):
            return

        cursor.execute("SELECT username FROM Users WHERE username = ?", (user_name,))
        result = cursor.fetchall()
        
        #Checks to make sure username is in the database
        if(len(result) == 1):
            while(logged_in == False):
                password = input("Enter your password:\n")
                cursor.execute("SELECT user_password, user_type FROM Users WHERE username = ? AND user_password = ?", (user_name, password,))
                result = cursor.fetchall()

                #Checks to make sure correct password has been entered
                if(len(result) > 0):
                    if(result[0][0] == password):
                        logged_in = True
                        username = user_name
                        usertype = result[0][1]
                        print("\nYou have successfully logged in!\nTaking you to the Main Menu...")
                        main_menu()  
                        break
                else:
                    print("\nInvalid Password!\n")  

        #Case the username does not exist in database
        else:
            print("\nInvalid Username!")      

def create_user():
    #Establishing necessary variables
    valid_user = False
    valid_password = False
    

    while(valid_user == False):
        clear_terminal()
        print("\n(Enter '0' to go back to the login menu)")
        user_name = input("Enter a username: \n")

        #Checks to make sure user does not want to go back to the login menu
        if(user_name == '0'):
            return
        
        cursor.execute("SELECT username FROM Users WHERE LOWER(username) = '{}'".format(user_name))
        if (cursor.fetchone() != None):
            #Checks to see if username already exists in database
            cursor.execute("INSERT INTO Users (username) VALUES (?)", (user_name,))
            conn.commit()

            #Password creation
            while(valid_password == False):
                password = input("Enter a password:\n")
                check_pass = input("Re-enter your password:\n")

                #Verification that the passwords match
                if(check_pass == password):
                    valid_user = True
                    valid_password = True
                    user_type = 1
                    bio = input("Enter a biography (character limit of 200):\n")

                    #Checks to make sure bio is the right length
                    while(len(bio) > 200):
                        print("Your bio is too long!\n")
                        bio = input("Enter a biography (character limit of 200):\n")

                    #Enter user into the 'Users' table
                    cursor.execute("UPDATE Users SET user_password = ?, user_type = ?, about_me = ? WHERE username = ?", (password, user_type, bio, user_name,))
                    conn.commit()
                    print("\nYou've made an account! Now try logging in!")
                    return
                #Case the passwords do not match
                else:
                    print("\nPasswords do not match!\n")
        else:
            #Case the username entered already exists in database
            print("\nUsername has already been taken!")

def profile_menu():
    #Establishing necessary variables
    option = ''
    global username

    while(option != '0'):
        clear_terminal()
        print("\nChoose an option:\n(Enter the number next to the option to select it)\n")
        option = input("0) Main Menu\n1) My Reviews\n2) My Favorite Artist/Band\n3) Delete Favorite Artist\n4) Add a Favorite Artist/Band\n")

        match(option):
            #Takes the user back to the main menu
            case '0':
                return
            #Displays all of the reviews made by the user
            case '1':
                print("\nMy Reviews:")
                display_user_reviews(username)
            #Displays the user's favorite artist(s)/band(s)
            case '2':
                cursor.execute("SELECT artist_name FROM Favorite_Artists WHERE username = ?", (username,))
                result = cursor.fetchall()
                table = tabulate(result, headers=['Artist Name'])
                
                print("\nMy Favorite Artists/Bands:")
                if(len(result) == 0):
                    print("none")
                else:
                    print(table)
            case '3':
                print("\n(Enter '0' to go back to the profile menu)")
                artist_name = input("Enter the name of the artist/band you would like to remove:\n")
                
                if(artist_name == '0'):
                    break
                
                cursor.execute("SELECT * FROM Favorite_Artists WHERE artist_name = ? AND username = ?", (artist_name, username,))
                if(cursor.fetchone() != None):
                    cursor.execute("DELETE FROM Favorite_Artists WHERE artist_name = ? AND username = ?", (artist_name, username,))
                    print("Artist ", artist_name, " removed from favorites.")
                else:
                    print('Artist already not in favorites.')
            #Allows the user to add a new favorite artist/band to their favorites list
            case '4':
                valid_artist = False

                while(valid_artist == False):
                    print("\n(Enter '0' to go back to the profile menu)")
                    artist_name = input("Enter the name of the artist/band you would like to add:\n")
                    
                    if(artist_name == '0'):
                        break
                    
                    cursor.execute("SELECT artist_name FROM Artist_Band WHERE artist_name = ?", (artist_name,))
                    result = cursor.fetchall()

                    if(len(result) == 0):
                        print("\nInvalid Artist!")
                    else:
                        cursor.execute("SELECT * FROM Favorite_Artists WHERE username = '{}' AND artist_name = '{}'".format(username, artist_name))
                        if(cursor.fetchone() == None):
                            cursor.execute("INSERT INTO Favorite_Artists VALUES(?, ?)", (username, artist_name,))
                            valid_artist = True
                            conn.commit()
                            print(artist_name, " has been successfully added to your favorites!\nReturning to Profile Menu...\n")
                        else:
                            print("\nArtist ", artist_name, " is already in your favorites!")
            case _:
                print("\nInvalid Input!")

def lookup_menu():
    option = ''

    while(option != '0'):
        clear_terminal()
        print("\nChoose an option:\n(Enter the number next to the option to select it)\n")
        option = input("0) Main Menu\n1) Artist Lookup\n2) Release Lookup\n3) Song Lookup\n4) User Lookup\n5) Review Lookup\n")

        match(option):
            case '0':
                return
            case '1':
                artist_lookup()
            case'2':
                release_lookup()
            case '3':
                song_lookup()
            case '4':
                user_lookup()
            case '5':
                review_choice = input('Show Reviews For:\n1) Release\n2) Song\n3) User\n')
                match(review_choice):
                    case '1':
                        review_lookup('Release')
                    case '2':
                        review_lookup('Song')
                    case '3':
                        review_lookup('User')
            case _:
                print("\nInvalid Input!")

def add_menu():
    option = ''

    while(option != '0'):
        clear_terminal()
        print("\nChoose an option:\n(Enter the number next to the option to select it)\n")
        option = input("0) Main Menu\n1) Add an Artist\n2) Add a Release\n3) Add a Song\n4) Add a Review\n")

        match(option):
            case '0':
                return
            case '1':
                add_artist()
            case '2':
                add_release()
            case '3':
                add_song()
            case '4':
                add_review()
            case _:
                print("\nInvalid Input!")

def edit_menu():
    global usertype
    option = ''

    while(option != '0'):
        clear_terminal()
        print("\nChoose an option:\n(Enter the number next to the option to select it)")

        match(usertype):
            case 1:
                option = input("0) Main Menu\n1) Edit Review\n2) Edit User\n")
                match(option):
                    case '0':
                        return
                    case '1':
                        edit_review()
                    case '2':
                        edit_user()
                    case _:
                        print("\nInvalid Input!")
            case 2:
                option = input("0) Main Menu\n1) Edit Artist\n2) Edit Release\n3) Edit Song\n4) Edit Review\n5) Edit User\n")
                match(option):
                    case '0':
                        return
                    case '1':
                        edit_artist()
                    case '2':
                        edit_release()
                    case '3':
                        edit_song()
                    case '4':
                        edit_review()
                    case '5':
                        edit_user()
                    case _:
                        print("\nInvalid Input!")
            case 3:
                option = input("0) Main Menu\n1) Edit Artist\n2) Edit Release\n3) Edit Song\n4) Edit Review\n5) Edit User\n")
                match(option):
                    case '0':
                        return
                    case '1':
                        edit_artist()
                    case '2':
                        edit_release()
                    case '3':
                        edit_song()
                    case '4':
                        edit_review()
                    case '5':
                        edit_user()
                    case _:
                        print("\nInvalid Input!")

def deletion_menu():
    global usertype
    option = ''

    while(option != '0'):
        clear_terminal()
        print("\nChoose an option:\n(Enter the number next to the option to select it)\n")
        
        match(usertype):
            case 1:
                option = input("0) Main Menu\n1) Delete Review\n2) Delete User\n")
                match(option):
                    case '0':
                        return
                    case '1':
                        delete_review()
                    case '2':
                        delete_user()
                    case _:
                        print("\nInvalid Input!")
            case 2:
                option = input("0) Main Menu\n1) Delete Review\n5) Delete User\n")
                match(option):
                    case '0':
                        return
                    case '1':
                        delete_review()
                    case '2':
                        delete_user()
                    case _:
                        print("\nInvalid Input!")
            case 3:
                option = input("0) Main Menu\n1) Delete Artist\n2) Delete Release\n3) Delete Song\n4) Delete Review\n5) Delete User\n")
                match(option):
                    case '0':
                        return
                    case '1':
                        delete_artist()
                    case '2':
                        delete_release()
                    case '3':
                        delete_song()
                    case '4':
                        delete_review()
                    case '5':
                        delete_user()
                    case _:
                        print("\nInvalid Input!")

#Iterate through page(s) of result(s)
def display_page(exit_view, resultPage, resultLeft, iterateMax, resultPerPage, resultType):
    if resultPage == 0 and resultLeft != 0:
                exit_parse = input('(>) Next Page (0) Exit: ')
                match(exit_parse):
                    case '>':
                        resultPage = resultPage + 1
                    case _:
                        exit_view = True
    elif resultLeft != 0:
        exit_parse = input('(<) Previous Page (>) Next Page (0) Exit: ')
        match(exit_parse):
            case '<':
                resultPage = resultPage - 1
                resultLeft = resultLeft + iterateMax + resultPerPage
            case '>':
                resultPage = resultPage + 1
            case _:
                exit_view = True
    elif resultPage != 0 and resultLeft == 0:
        print('All Matching ' + resultType + ' Displayed')
        exit_parse = input('(<) Previous Page (0) Exit: ')
        match(exit_parse):
            case '<':
                resultPage = resultPage - 1
                resultLeft = iterateMax + resultPerPage
            case _:
                exit_view = True
    else:
        print('All Matching ' + resultType + ' Displayed')
        exit_parse = input('(0) Exit: ')
        match(exit_parse):
            case _:
                exit_view = True
    clear_terminal()
    return(exit_view, resultPage, resultLeft)

def artist_lookup():
    clear_terminal()
    artist = input("Enter Artist Name: ").lower()
    if artist != 0 and artist != '':
        cursor.execute("SELECT artist_name FROM Artist_Band WHERE LOWER(artist_name) = ?", (artist,))
        if (cursor.fetchone() != None):
            cursor.execute("SELECT artist_name, biography FROM Artist_Band WHERE LOWER(artist_name) = ?", (artist,))
            artist_name, biography = cursor.fetchone()
            cursor.execute("SELECT COUNT(*) FROM Favorite_Artists WHERE artist_name = ?", (artist,))
            fav_count = cursor.fetchone()[0]

            artist_name = artist_name if len(artist_name) < 30 else artist_name[:30] + '...'
            release_count = count_releases(artist)

            clear_terminal()
            print ('Artist{0:29}User Favorites{0:2}Releases{0:2}Blurb'.format(""))
            print ('{:<35}{:<16}{:<10}{}'.format(artist_name, fav_count, release_count, biography))
        else:
            print('Artist not found')
        input('(0) Exit: ')
    print('Returning to previous menu...')

def user_lookup():
    clear_terminal()
    user = input("Enter Username: ").lower()
    if user != 0 and user != '':
        cursor.execute("SELECT username FROM Users WHERE LOWER(username) = ?", (user,))
        if (cursor.fetchone() != None):
            cursor.execute("SELECT username, about_me FROM Users WHERE LOWER(username) = ?", (user,))
            user, about_me = cursor.fetchone()
            cursor.execute("SELECT COUNT(*) FROM Review WHERE username = ?", (user,))
            review_count = cursor.fetchone()[0]
            clear_terminal()
            print ('User{0:14}Reviews{0:2}About Me'.format(""))
            print ('{:<18}{:<9}{}'.format(user, review_count, about_me))
        else:
            print('User not found')
        input('(0) Exit: ')
    print('Returning to previous menu...')

def release_lookup():
    clear_terminal()
    search_type = input("Search Releases By:\n1) Release Title\n2) Artist\n3) Label\n4) Year\n5) Type(Album, EP, Single)\n")
    match(search_type):
        case '1':
            query_attr = 'release_name'
            input_string = 'Enter Release Title: '
        case '2':
            query_attr = 'main_artist'
            input_string = 'Enter Artist: '
        case '3':
            query_attr = 'label'
            input_string = 'Enter Label Name: '
        case '4':
            query_attr = 'release_year'
            input_string = 'Enter Year: '
        case '5':
            query_attr = 'release_type'
            input_string = 'Album, EP, or Single: '
        case _:
            print("Returning to previous menu...")
            return
    clear_terminal()

    #Grab search item and check existence of a matching release
    match_attr = input(input_string).lower()
    cursor.execute("SELECT release_name FROM Releases WHERE LOWER({}) = '{}'".format(query_attr, match_attr))
    resultsFound = len(cursor.fetchall())
    if (resultsFound > 0):
        #Get sorting and order method from user
        print("{} Result(s) Found".format(resultsFound))
        sort_type = input("Sort by:\n1) Release Title\n2) Artist\n3) Label\n4) Year\n5) Type\n6) Rating\n")
        match(sort_type):
            case '1':
                query_sort_attr = 'release_name'
            case '2':
                query_sort_attr = 'main_artist'
            case '3':
                query_sort_attr = 'label'
            case '4':
                query_sort_attr = 'release_year'
            case '5':
                query_sort_attr = 'release_type'
            case '6':
                query_sort_attr = 'avg_rating'
            case _:
                print("Returning to previous menu...")
                return
        order_type = input("Sort Order:\n1) Ascending\n2) Descending\n")
        match(order_type):
            case '1':
                query_sort_order = 'ASC'
            case '2':
                query_sort_order = 'DESC'
            case _:
                print("Returning to previous menu...")
                return
        clear_terminal()

        #Grab result(s) of query
        cursor.execute("SELECT release_name, main_artist, release_type, label, release_year, avg_rating, release_id FROM Releases WHERE LOWER({}) = '{}' ORDER BY LOWER({}) {}".format(query_attr, match_attr, query_sort_attr, query_sort_order))
        result = cursor.fetchall()

        #Display page(s) of result(s)
        exit_view = False
        resultPage = 0
        resultLeft = len(result)
        resultPerPage = 10
        while (exit_view != True):
            print('#  ID  Release Title{0:27}Artist{0:29}Songs{0:2}Type{0:3}Label{0:25}Year  AvgRating'.format(""))
            
            #Set results per page, if results left are less than ten then display all results, if greater then display ten
            if resultLeft > resultPerPage:
                iterateMax = resultPerPage
            else:
                iterateMax = resultLeft
            
            #Loop through and print results that are left
            for i in range(iterateMax):
                currentResult = len(result) - resultLeft
                release_name, main_artist, release_type, label, release_year, avg_rating, release_id = result[currentResult]

                release_name = release_name if len(release_name) <= 35 else release_name[:35] + '...'
                main_artist = main_artist if len(main_artist) <= 30 else main_artist[:30] + '...'
                label = label if len(label) <= 25 else label[:25] + '...'
                song_count = count_songs(release_id)

                print('{:<3}{:<4}{:<40}{:<35}{:<7}{:<7}{:<30}{:<6}{}'.format(currentResult + 1, release_id, release_name, main_artist, song_count, release_type, label, release_year, avg_rating))
                resultLeft = resultLeft - 1

            #Check which page of results user is on and how many results are left, give option to iterate or exit
            exit_view, resultPage, resultLeft = display_page(exit_view, resultPage, resultLeft, iterateMax, resultPerPage, 'Releases')
    else:
        print('No Release Found')
        input('(0) Exit: ')

    print("Returning to previous menu...")

def song_lookup():
    clear_terminal()
    cursor.execute("""
    CREATE TEMP VIEW song_release AS SELECT song_name, runtime, main_artist, featured_artist, track_num, release_name, Releases.release_id AS release_id,
    release_type, release_year, Song.avg_rating AS avg_rating FROM Song INNER JOIN Releases ON Song.release_id = Releases.release_id
    """)
    search_type = input('Search by:\n1) Song Title\n2) Artist\n3) Featured Artist\n4) Release Title\n')
    match(search_type):
        case '1':
            query_attr = 'song_name'
            input_string = 'Enter Song Title: '
        case '2':
            query_attr = 'main_artist'
            input_string = 'Enter Artist: '
        case '3':
            query_attr = 'featured_artist'
            input_string = 'Enter Featured Artist: '
        case '4':
            query_attr = 'release_name'
            input_string = 'Enter Release Title: '
        case _:
            print("Returning to previous menu...")
            return
    clear_terminal()

    match_attr = input(input_string).lower()
    cursor.execute("SELECT song_name FROM song_release WHERE LOWER({}) = '{}'".format(query_attr, match_attr))
    resultsFound = len(cursor.fetchall())
    if (resultsFound > 0):
        #Get sorting and order method from user
        print("{} Result(s) Found".format(resultsFound))
        sort_type = input("Sort by:\n1) Song Name\n2) Main Artist\n3) Featured Artist\n4) Year\n5) Release Title\n6) Track Number\n7) Rating\n")
        match(sort_type):
            case '1':
                query_sort_attr = 'song_name'
            case '2':
                query_sort_attr = 'main_artist'
            case '3':
                query_sort_attr = 'featured_artist'
            case '4':
                query_sort_attr = 'release_year'
            case '5':
                query_sort_attr = 'release_name'
            case '6':
                query_sort_attr = 'track_num'
            case '7':
                query_sort_attr = 'avg_rating'
            case _:
                print("Returning to previous menu...")
                return
        order_type = input("Sort Order:\n1) Ascending\n2) Descending\n")
        match(order_type):
            case '1':
                query_sort_order = 'ASC'
            case '2':
                query_sort_order = 'DESC'
            case _:
                print("Returning to previous menu...")
                return
        clear_terminal()

        #Grab result(s) of query
        if query_sort_attr == 'track_num':
            cursor.execute("SELECT * FROM song_release WHERE LOWER({}) = '{}' ORDER BY release_name ASC, {} {}".format(query_attr, match_attr, query_sort_attr, query_sort_order))
        else:
            cursor.execute("SELECT * FROM song_release WHERE LOWER({}) = '{}' ORDER BY LOWER({}) {}".format(query_attr, match_attr, query_sort_attr, query_sort_order))
        result = cursor.fetchall()

        #Display page(s) of result(s)
        exit_view = False
        resultPage = 0
        resultLeft = len(result)
        resultPerPage = 10
        while (exit_view != True):
            print('#{0:2}Song Name{0:24}Time{0:3}Artist{0:29}ft. Artist{0:15}Track #{0:2}Release{0:15}-->{0:15}Type{0:3}Year{0:2}Rating'.format(""))
            
            #Set results per page, if results left are less than ten then display all results, if greater then display ten
            if resultLeft > resultPerPage:
                iterateMax = resultPerPage
            else:
                iterateMax = resultLeft
            
            #Loop through and print results that are left
            for i in range(iterateMax):
                currentResult = len(result) - resultLeft
                song_name, runtime, main_artist, featured_artist, track_num, release_name, release_id, release_type, release_year, avg_rating = result[currentResult]
                
                #Formatting for printing to terminal
                time_min, time_sec = divmod(runtime, 60)
                time_min = '{:02}'.format(time_min)
                time_sec = '{:<02}'.format(time_sec)

                song_name = song_name if len(song_name) <= 28 else song_name[:28] + '...'
                main_artist = main_artist if len(main_artist) <= 30 else main_artist[:30] + '...'
                featured_artist = featured_artist if  featured_artist != None else ''
                featured_artist = featured_artist if len(featured_artist) <= 20 else featured_artist[:20] + '...'
                release_name = release_name if len(release_name) <= 35 else release_name[:35] + '...'
                track_num = '{:^3}/{:^4}'.format(track_num, count_songs((release_id)))

                print('{:<3}{:33}{}:{:<4}{:35}{:25}{:<9}{:40}{:7}{:<6}{}'.format(currentResult + 1, song_name, time_min, time_sec, main_artist, featured_artist, track_num, release_name, release_type, release_year, avg_rating))
                resultLeft = resultLeft - 1

            #Check which page of results user is on and how many results are left, give option to iterate or exit
            exit_view, resultPage, resultLeft = display_page(exit_view, resultPage, resultLeft, iterateMax, resultPerPage, 'Songs')
    else:
        print("No Song Found")
        input('(0) Exit: ')

    print("Returning to previous menu...")

def review_lookup(reviewType):
    clear_terminal()
    match(reviewType):
        case 'User':
            pass
        case _:
            release_id = input('Release ID: ')
            while (not release_id.isdigit() and (release_id != 0 and release_id != '')):
                release_id = input('Release ID must be positive integer\nRelease ID: ')
            if (release_id == 0 or release_id == ''):
                print('Returning to previous menu...')
                return
    
    match(reviewType):
        case 'Song':
            review_item_name = input('Song Title: ')
            review_attr = 'song_name'
            cursor.execute("SELECT review_id FROM Review WHERE LOWER({}) = '{}' AND release_id = {}".format(review_attr, review_item_name.lower(), release_id))
        case 'Release':
            cursor.execute("SELECT release_name FROM Releases WHERE release_id = {}".format(release_id))
            release_name = cursor.fetchone()
            if release_name != None: review_item_name = release_name[0]
            review_attr = 'release_id'
            cursor.execute("SELECT review_id FROM Review WHERE release_id = {} AND song_name IS NULL".format(release_id))
        case 'User':
            userquery = input('Username: ').lower()
            cursor.execute("SELECT username FROM Users WHERE LOWER(username) = '{}'".format(userquery))
            userresult = cursor.fetchone()
            if(userresult != None):
                display_user_reviews(userresult[0])
            else:
                print('User not found')
            print('Returning to previous menu...')
            return
             
    review_id_list = cursor.fetchall()
    resultsFound = len(review_id_list)

    if (resultsFound > 0):
        print("{} Result(s) Found".format(resultsFound))
        clear_terminal()

        result = []
        for entry in review_id_list:
            cursor.execute("SELECT username, review_time, review_date, review_description, rating, review_id FROM Review WHERE review_id = {} ORDER BY review_date DESC".format(*entry))
            row = cursor.fetchone()
            if row != None:
                result.append(row)

        exit_view = False
        resultPage = 0
        resultLeft = len(result)
        resultPerPage = 5
        startLine = 0
        endLine = 50
        while (exit_view != True):
            #Set results per page, if results left are less than ten then display all results, if greater then display ten
            if resultLeft > resultPerPage:
                iterateMax = resultPerPage
            else:
                iterateMax = resultLeft
            
            #Loop through and print results that are left
            for i in range(iterateMax):
                cursor.execute("SELECT main_artist FROM Releases WHERE release_id = {}".format(release_id))
                artist = cursor.fetchone()[0]

                currentResult = len(result) - resultLeft
                user, time, review_date, review_description, rating, review_id = result[currentResult]
                instance_item_name = review_item_name if len(str(review_item_name)) <= 35 else review_item_name[:35] + '...'
                header = ("| {} posted a review for '{}' by '{}' at {} on {:<4}\n".format(user, instance_item_name, artist, time, review_date))
                print('_'*(len(header)-1))
                print(header)

                split_index = 0
                while (startLine != len(review_description)):
                    split_index = review_description.rfind(' ', startLine, endLine)
                    if split_index == -1 or endLine >= len(review_description):
                        print('\t{}'.format(review_description[startLine:]))
                        startLine = len(review_description)
                    else:
                        print('\t{}'.format(review_description[startLine:split_index]))
                        startLine = split_index + 1
                        endLine = startLine + 50
                print('\n\tRating: {}'.format(rating))
                print('\tReview ID: {}'.format(review_id))
                print('_'*(len(header)-1) + '|')
                resultLeft = resultLeft - 1
            #Check which page of results user is on and how many results are left, give option to iterate or exit
            exit_view, resultPage, resultLeft = display_page(exit_view, resultPage, resultLeft, iterateMax, resultPerPage, 'Reviews')
    else:
        print('No Review Found')
        input('(0) Exit:')
    print("Returning to previous menu...")

def add_artist():
    valid_artist = False

    while(valid_artist == False):
        clear_terminal()
        print("\n(Enter '0' to go back to the main menu)")
        artist_name = input("Enter the name of the artist/band you'd like to add:\n")

        if(artist_name == '0'):
            print("\nReturning to Add Menu...\n")
            return
        
        cursor.execute("SELECT artist_name FROM Artist_Band WHERE artist_name = ?", (artist_name,))
        result = cursor.fetchall()

        if(len(result) == 0):
            bio = input("Enter a biography for the artist/band (character limit of 200):\n")
                
            while(len(bio) > 200):
                print("\nThe bio is too long!\n")
                bio = input("Enter a biography for the artist/band (character limit of 200):\n")

            cursor.execute("INSERT INTO Artist_Band VALUES(?, ?)", (artist_name, bio,))
            conn.commit()
            valid_artist = True

            print("\nYou've successfully added a new artist/band!")
            return
        else:
            print("\nThis artist already exists!")

def add_release():
    valid_release = False
    valid_artist = False

    while(valid_release == False):
        clear_terminal()
        print("\n(Enter '0' to go back to the main menu)")
        release_name = input("Enter the name of the release you'd like to add:\n")

        if(release_name == '0'):
            print("\nReturning to Add Menu...")
            return
        
        while(valid_artist == False):
            main_artist = input("Enter the name of the main artist:\n")
            cursor.execute("SELECT artist_name FROM Artist_Band WHERE artist_name = ?", (main_artist,))
            result = cursor.fetchall()
            if(len(result) == 0):
                print("\nInvalid Artist!")
            else:
                valid_artist = True

        release_year = input("Enter the year of release:\n")
        label = input("Enter the label the release was released under:\n")
        release_type = input("Enter the release type of the release (Single, Album, or EP):\n")
        release_id = generate_ID("Releases")

        cursor.execute("SELECT release_id FROM Releases WHERE release_name = ? AND main_artist = ? AND release_year = ? AND label = ? AND release_type = ?", (release_name, main_artist, release_year, label, release_type,))
        result = cursor.fetchall()

        if(len(result) == 0):
            cursor.execute("INSERT INTO Releases VALUES(?, ?, ?, ?, ?, ?, ?)", (release_id, release_name, main_artist, release_year, label, release_type, 0))
            conn.commit()
            valid_release = True
            print("\nYou've successfully added a new release!")
            return
        else:
            print("\nThis release already exists!")
        
def add_song():
    valid_song = False
    valid_release = False

    while(valid_song == False):
        clear_terminal()
        print("\n(Enter '0' to go back to the main menu)")
        song_name = input("Enter the name of the song:\n")

        if(song_name == '0'):
            print("\nReturning to Add Menu...")
            return
        
        runtime = input("Enter the total runtime of the song (in seconds):\n")
        featured = input("Enter the name of the featured artist (if any):\n")

        while(valid_release == False):
            option = input("Does this song belong on a(n):\n1) Single\n2) Album\n3) EP\n")

            match(option):
                case '1':
                    release_name = input("Enter the name of the release the song belongs on:\n")
                    main_artist = input("Enter the name of the main artist for the release:\n")
                    released = input("Enter the release year for the release:\n")
                    cursor.execute("SELECT release_id FROM Releases WHERE release_name = ? AND release_type = ? AND main_artist = ? AND release_year = ?", (release_name, "Single", main_artist, released,))
                    result = cursor.fetchall()

                    if(len(result) == 0):
                        print("\nThat release doesn't exist!")
                        print("Taking you to add a release...")
                        add_release()
                    else:
                        release_id = result[0][0]
                        valid_release = True
                case '2':
                    release_name = input("Enter the name of the release the song belongs on:\n")
                    main_artist = input("Enter the name of the main artist for the release:\n")
                    released = input("Enter the release year for the release:\n")
                    cursor.execute("SELECT release_id FROM Releases WHERE release_name = ? AND release_type = ? AND main_artist = ? AND release_year = ?", (release_name, "Album", main_artist, released,))
                    result = cursor.fetchall()

                    if(len(result) == 0):
                        print("\nThat release doesn't exist!")
                        print("Taking you to add a release...")
                        add_release()
                    else:
                        release_id = result[0][0]
                        valid_release = True
                case '3':
                    release_name = input("Enter the name of the release the song belongs on:\n")
                    main_artist = input("Enter the name of the main artist for the release:\n")
                    released = input("Enter the release year for the release:\n")
                    cursor.execute("SELECT release_id FROM Releases WHERE release_name = ? AND release_type = ? AND main_artist = ? AND release_year = ?", (release_name, "EP", main_artist, released,))
                    result = cursor.fetchall()

                    if(len(result) == 0):
                        print("\nThat release doesn't exist!")
                        print("Taking you to add a release...")
                        add_release()
                    else:
                        release_id = result[0][0]
                        valid_release = True
                case _:
                    print("\nInvalid Input!")

        cursor.execute("SELECT track_num FROM Song WHERE release_id = ?", (release_id,))
        result = cursor.fetchall()
        track_num = (len(result) + 1)

        try:
            cursor.execute("INSERT INTO Song VALUES(?, ?, ?, ?, ?, ?)", (track_num, song_name, runtime, release_id, featured, 0))
            conn.commit()
            valid_song = True
            print("You've successfully added ", song_name, " to a release!\nReturning to Add Menu...")
        except(sqlite3.OperationalError):
            print("\nThe song already exists on this release!")

def add_review():
    valid_review = False

    while(valid_review == False):
        clear_terminal()
        print("\n(Enter '0' to go back to the main menu)")
        review = input("What would you like to review?\n1) Release\n2) Song\n")

        review_id = generate_ID("Review")

        match(review):
            case '0':
                return
            case '1':
                release_name = input("Enter the name of the release you would like to review:\n")
                release_type = input("Enter the type of release you would like to review:\n")
                main_artist = input("Enter the name of the main artist for the release:\n")
                released = input("Enter the release year for the release:\n")
                cursor.execute("SELECT release_id FROM Releases WHERE release_name = ? AND release_type = ? AND main_artist = ? AND release_year = ?", (release_name, release_type, main_artist, released,))
                result = cursor.fetchall()

                if(len(result) == 0):
                    print("\nThat release doesn't exist!")
                else:
                    release_id = result[0][0]
                    desc = input("Enter what you would like to say in your review (character limit of 200):\n")
                    
                    while(len(desc) > 200):
                        print("\nDescription is too long!\n")
                        desc = input("Enter what you would like to say in your review (character limit of 200):\n")
                        
                    rating = input("Enter what rating (on a scale of 0-5, with 0 being the lowest and 5 being the highest) you would give this release:\n")

                    if(int(rating) < 0 or int(rating) > 5):
                        print("\nInvalid rating!\n")
                        rating = input("Enter what rating (on a scale of 0-5, with 0 being the lowest and 5 being the highest) you would give this release:\n")

                    date =  ('%s' % datetime.date.today())
                    time = ('{:%H:%M:%S}'.format(datetime.datetime.now()))

                    cursor.execute("INSERT INTO Review (username, review_id, release_id, review_description, rating, review_date, review_time) VALUES(?, ?, ?, ?, ?, ?, ?)", (username, review_id, release_id, desc, rating, date, time))
                    conn.commit()

                    valid_review = True
                    calc_avg_rating(review_id)
                    print("\nReview has been added!")
            case '2':
                valid_input = False

                while(valid_input == False):
                    song_name = input("Enter the name of the song you would like to review:\n")
                    artist = input("Enter the name of the main artist for the song:\n")

                    cursor.execute("SELECT artist_name FROM Artist_Band WHERE artist_name = ?", (artist,))
                    result = cursor.fetchall()

                    if(len(result) == 1):
                        cursor.execute("SELECT release_id FROM Song WHERE song_name = ?", (song_name,))
                        result = cursor.fetchall()

                        if(len(result) == 1):
                            valid_input = True
                            release_id = int(result[0][0])
                            desc = input("Enter what you would like to say in your review (character limit of 200):\n")
                                    
                            while(len(desc) > 200):
                                print("\nDescription is too long!\n")
                                desc = input("Enter what you would like to say in your review (character limit of 200):\n")
                                        
                            rating = input("Enter what rating (on a scale of 0-5, with 0 being the lowest and 5 being the highest) you would give this song:\n")

                            while(int(rating) < 0 or int(rating) > 5):
                                print("\nInvalid rating!\n")
                                rating = input("Enter what rating (on a scale of 0-5, with 0 being the lowest and 5 being the highest) you would give this song:\n")

                            date =  ('%s' % datetime.date.today())
                            time = ('{:%H:%M:%S}'.format(datetime.datetime.now()))

                            cursor.execute("INSERT INTO Review (username, review_id, song_name, release_id, review_description, rating, review_date, review_time) VALUES(?, ?, ?, ?, ?, ?, ?, ?)", (username, review_id, song_name, release_id, desc, rating, date, time))
                            conn.commit()

                            valid_review = True
                            print("\nReview has been added!")
                            calc_avg_rating(review_id)
                            return
                    else:
                        print("\nThat song does not exist!")
            case _:
                print("\nInvalid Input!")

def edit_artist():
    valid_edit = False
    while(valid_edit == False):
        clear_terminal()
        print("\n(Enter '0' to go back to the main menu)")
        option = input("What would you like to edit?\n1) Artist Name\n2) Biography\n3) Both\n")
        if option == '0' or option == '': return

        artist = input("What is the name of the artist you wish to edit?\n")
        if artist == '0' or artist == '': return

        cursor.execute("SELECT artist_name FROM Artist_Band WHERE artist_name = ?", (artist,))
        result = cursor.fetchall()

        if(len(result) == 1):
            match(option):
                case '1':
                    artist_name = input("Enter the updated name:\n")
                    cursor.execute("SELECT artist_name FROM Artist_Band WHERE artist_name = ?", (artist_name,))
                    result = cursor.fetchall()

                    if(len(result) == 0):
                        cursor.execute("UPDATE Artist_Band SET artist_name = ? WHERE artist_name = ?", (artist_name, artist,))
                        cursor.execute("UPDATE Releases SET main_artist = ? WHERE main_artist = ?", (artist_name, artist,))
                        cursor.execute("UPDATE Favorite_Artists SET artist_name ? WHERE artist_name = ?", (artist_name, artist,))
                        cursor.execute("UPDATE Song SET featured_artist = ? WHERE featured_artist = ?", (artist_name,artist,))
                        conn.commit()
                        print("\nArtist name successfully updated!")
                        valid_edit = True
                        return
                    else:
                        print("\nThis artist already exists!")
                case '2':
                    bio = input("Enter the updated biography:\n")
                    cursor.execute("UPDATE Artist_Band SET biography = ? WHERE artist_name = ?", (bio, artist,))
                    conn.commit()
                    print("\nArtist biography successfully updated!")
                    valid_edit = True
                    return
                case '3':
                    artist_name = input("Enter the updated name:\n")
                    bio = input("Enter the updated biography:\n")

                    cursor.execute("SELECT artist_name FROM Artist_Band WHERE artist_name = ?", (artist_name,))
                    result = cursor.fetchall()

                    if(len(result) == 0):
                        cursor.execute("UPDATE Artist_Band SET artist_name = ?, biography = ? WHERE artist_name = ?", (artist_name, bio, artist,))
                        cursor.execute("UPDATE Releases SET main_artist = ? WHERE main_artist = ?", (artist_name, artist,))
                        cursor.execute("UPDATE Favorite_Artists SET artist_name ? WHERE artist_name = ?", (artist_name, artist,))
                        cursor.execute("UPDATE Song SET featured_artist = ? WHERE featured_artist = ?", (artist_name,artist,))
                        conn.commit()
                        print("\nArtist name and biography successfully updated!")
                        valid_edit = True
                        return
                    else:
                        print("\nThis artist already exists!")
                case _:
                    print("\nInvalid Input!")
        else:
            print("\nArtist ", artist, " does not exist!")

def edit_release():
    valid_edit = False

    while(valid_edit == False):
        clear_terminal()
        done = False
        print("\n(Enter '0' to go back to the main menu)")
        release = input("What is the name of the release you wish to edit?\n")
        if release == '0': return

        artist = input("What is the name of the artist on the release you wish to edit?\n")
        if artist == '0': return

        type = input("What is the type of the release you wish to edit?\n")
        if type == '0': return
        
        cursor.execute("SELECT release_id FROM Releases WHERE release_name = ? AND main_artist = ? AND release_type = ?", (release, artist, type,))
        result = cursor.fetchall()
        
        if(len(result) == 1):
            while(done == False):
                option = input("\nWhat would you like to edit?\n1) Release Name\n2) Main Artist\n3) Release Year\n4) Label\n5) Release Type\n")
                match(option):
                    case '0':
                        return
                    case '1':
                        name = input("Enter the updated name of the release:\n")
                        cursor.execute("UPDATE Releases SET release_name = ? WHERE release_id = ?", (name, int(result[0][0]),))
                        conn.commit()
                        print("\nRelease name successfully updated!")
                    case '2':
                        valid_artist = False
                        while(valid_artist == False):
                            artist_name = input("Enter the updated name of the main artist on the release:\n")
                            cursor.execute("SELECT artist_name FROM Artist_Band WHERE artist_name = ?", (artist_name,))
                            exists = cursor.fetchall()

                            if(len(exists) == 1):
                                valid_artist = True
                                cursor.execute("UPDATE Releases SET main_artist = ? WHERE release_id = ?", (artist_name, int(result[0][0])))
                                conn.commit()
                                print("\nRelease main artist successfully updated!")
                            else:
                                print("\nArtist does not exist!")
                    case '3':
                        year = input("Enter the updated release year for the release:\n")
                        cursor.execute("UPDATE Releases SET release_year = ? WHERE release_id = ?", (year, int(result[0][0])))
                        conn.commit()
                        print("\nRelease year of release successfully updated!")
                    case '4':
                        label = input("Enter the updated label for the release:\n")
                        cursor.execute("UPDATE Releases SET label = ? WHERE release_id = ?", (label, int(result[0][0])))
                        conn.commit()
                        print("\nRelease label successfully updated!")
                    case '5':
                        release_type = input("Enter the updated release type for the release:\n")
                        cursor.execute("UPDATE Releases SET release_type = ? WHERE release_id = ?", (release_type, int(result[0][0])))
                        conn.commit()
                        print("\nRelease type of release successfully updated!")
                    case _:
                        print("\nInvalid Input!")
                
                answered = False
                while(answered == False):
                    stop = input("\nDo you want to keep editing values on this release?\n1) Yes\n2) No\n")
                    match(stop):
                        case '1':
                            answered = True
                        case '2':
                            answered = True
                            done = True
                            valid_edit = False
                        case _:
                            print("\nInvalid Input!")
        else:
            print("\nRelease does not exist!")

def edit_song():
    clear_terminal()
    release = input('Enter Release ID: ')
    song = input('Enter Song Title: ').lower()
    if (release != 0 and release != '') and (song != 0 and song != ''):
        cursor.execute("SELECT song_name FROM Song WHERE LOWER(song_name) = '{}' AND release_id = {}".format(song, release))
        if(cursor.fetchone() != None):
            edit_type = input('Edit:\n1) Song Name\n2) Release ID\n3) Track #\n4) Runtime (sec)\n5) Featured Artist\n')
            match(edit_type):
                case '1':
                    prompt = 'Song Name: '
                    edit_attr = 'song_name'
                case '2':
                    prompt = 'Release ID: '
                    edit_attr = 'release_id'
                case '3':
                    prompt = 'Track #: '
                    edit_attr = 'track_num'
                case '4':
                    prompt = 'Runtime (sec): '
                    edit_attr = 'runtime'
                case '5':
                    prompt = 'Featured Artist: '
                    edit_attr = 'featured_artist'
                case _:
                    print("Returning to previous menu...")
                    return
            update_attr = input('Enter New ' + prompt)
            if(update_attr != 0 or update_attr != ''):
                match(edit_type):
                    case '1':
                        while (len(update_attr) > 100 and (update_attr != 0 and update_attr != '')):
                            update_attr = input('Title length too long > (100 char)\nReinput New Song Title: ')
                        cursor.execute("SELECT song_name FROM Song WHERE song_name = '{}' AND release_id = {}".format(update_attr, release))
                        if (cursor.fetchone() != None):
                            print('A song with this title already exists within this release!')
                            update_attr = 0
                    case '2':
                        while (not update_attr.isdigit()) and (update_attr != 0 and update_attr != '') :
                            update_attr = input('Release ID must be a positive integer\nReinput New Release ID: ')
                        cursor.execute("SELECT release_id FROM Releases WHERE release_id = {}".format(update_attr))
                        if (cursor.fetchone() != None):
                            cursor.execute("SELECT song_name FROM Song WHERE LOWER(song_name) = '{}' AND release_id = {}".format(song, update_attr))
                            if (cursor.fetchone() != None):
                                print("A song with this title already exists within this release!")
                                update_attr = 0
                            else:
                                cursor.execute("SELECT track_num FROM Song WHERE LOWER(song_name) = '{}' AND release_id = {}".format(song, release))
                                trackNum = cursor.fetchone()[0]
                                cursor.execute("SELECT song_name FROM Song WHERE track_num = {} AND release_id = {}".format(trackNum, update_attr))
                                if (cursor.fetchone() != None):
                                    print("This Release already has a song of the same Track #.")
                                    update_attr = 0
                        else:
                            print("Release not found")
                            update_attr = 0
                    case '3':
                        while (not update_attr.isdigit()) and (update_attr != 0 and update_attr != '') :
                            update_attr = input('Track # must be a positive integer\nReinput New Track #: ')
                        cursor.execute("SELECT song_name FROM Song WHERE track_num = {} AND release_id = {}".format(update_attr, release))
                        if (cursor.fetchone() != None):
                            print("A song with the same Release ID already has this Track #.")
                            update_attr = 0
                    case '4':
                        while (not update_attr.isdigit()) and (update_attr != 0 and update_attr != '') :
                            update_attr = input('Runtime must be a positive integer\nReinput New Runtime: ')
                    case '5':
                        while (len(update_attr) > 40 and (update_attr != 0 and update_attr != '')):
                            update_attr = input('Featured Artist name too long > (40 char)\nReinput New Featured Artist: ')
                        cursor.execute("SELECT artist_name FROM Arist_Band WHERE LOWER(artist_name) = '{}'".format(update_attr))
                        result = cursor.fetchone()
                        if (cursor.fetchone() != None):
                            update_attr = result[0]
                        else:
                            print('Artist not found')
                            update_attr = 0
                if(update_attr == 0 or (update_attr == '' and edit_type != 5)):
                    print("Returning to previous menu...")
                    return
                cursor.execute("UPDATE Song SET {} = '{}' WHERE release_id = {} AND LOWER(song_name) = '{}'".format(edit_attr, update_attr, release, song))
                conn.commit()
                print('Edit commited.')
            else:
                print("Returning to previous menu...")
                return
        else:
            print('Song not found')
        input('(0) Exit:')
    print('Returning to previous menu...')

def edit_review():
    clear_terminal()
    global username
    global usertype

    clear_terminal()
    match(usertype):
        case 1:
            user = username.lower()
        case _:
            user = input('Enter Username: ').lower()
    review = input('Enter Review ID: ')

    if (user != 0 and user != '') and (review != 0 and review != ''):
        cursor.execute("SELECT review_id FROM Review WHERE username = '{}' AND review_id = {}".format(user, review))
        if (cursor.fetchone() != None):
            clear_terminal()
            edit_type = input('Edit:\n1) Description\n2) Rating\n')
            match(edit_type):
                case '1':
                    prompt = 'Description: '
                    edit_attr = 'review_description'
                case '2':
                    prompt = 'Rating (0-5): '
                    edit_attr = 'rating'
                case _:
                    print('Returning to previous menu...')
                    return
            clear_terminal()
            update_attr = input('Enter New ' + prompt)
            if(update_attr != 0 and update_attr != ''):
                match(edit_type):
                    case '1':
                        while(len(update_attr) > 200 and (update_attr != 0 and update_attr != '')):
                            update_attr = input('Description improper length ( empty or > (200 char) )\nEnter new description:\n')
                    case '2':
                        while(not update_attr.isdigit()):
                            update_attr = input('Rating must be positive integer (0-5)\nEnter new rating: ')
                if (update_attr == 0 and update_attr == ''):
                    print('Returning to previous menu...')
                    return
                cursor.execute("UPDATE Review SET {} = '{}' WHERE LOWER(username) = '{}' AND review_id = {}".format(edit_attr, update_attr, user, review))
                conn.commit()
                print('Edit commited.')
            else:
                print('Returning to previous menu...')
        else:
            print('Review not found')
        input('(0) Exit: ')
    print('Returning to previous menu...')

def edit_user():
    valid_edit = False
    global username
    global usertype

    while(valid_edit == False):
        clear_terminal()
        print("\n(Enter '0' to go back to the main menu)")
        if(usertype == 1 or usertype == 2):
            option = input("\nWhat would you like to edit?\n1) Username\n2) Password\n3) About Me\n")
            match(option):
                case '1':
                    valid_user = False
                        
                    while(valid_user == False):
                        user_name = input("Enter what you want to change your username to:\n")
                        cursor.execute("SELECT username FROM Users WHERE LOWER(username) = '{}'".format(user_name.lower()))
                        result = cursor.fetchall()

                        if(len(result) == 0):
                            cursor.execute("UPDATE Users SET username = '{}' WHERE LOWER(username) = '{}'".format(user_name, username.lower()))
                            cursor.execute("UPDATE Review SET username = '{}' WHERE LOWER(username) = '{}'".format(user_name, username.lower()))
                            conn.commit()
                            print("\nUsername successfully updated!\nLogging you out...")
                            valid_user = True
                            valid_edit = True
                            login_menu()
                            break
                        else:
                            print("\nThis username has already been taken!")
                case '2':
                    valid_pass = False

                    while(valid_pass == False):
                        password = input("Enter your new password:\n")
                        check = input("Re-enter your new password:\n")

                        if(check == password):
                            cursor.execute("UPDATE Users SET user_password = '{}' WHERE LOWER(username) = '{}'".format(password, username.lower()))
                            conn.commit()
                            print("\nPassword successfully updated!\nLogging you out...")
                            valid_pass = True
                            valid_edit = True
                            login_menu()
                            break
                        else:
                            print("\nPasswords do not match!")
                case '3':
                    bio = input("\nEnter your new about me (character limit of 200):\n")

                    if(len(bio) > 200):
                        print("\nYour about me is too long!")
                        bio = input("\nEnter your new about me (character limit of 200):\n")
                    else:
                        cursor.execute("UPDATE Users SET about_me = '{}' WHERE LOWER(username) = '{}'".format(bio, username.lower()))
                        conn.commit()
                        print("\nAbout Me successfully updated!")
                        return
                case _:
                    print("\nInvalid Input!")
        else:
            valid_username = False
            while(valid_username == False):
                user = input("Enter the username of the user you would like to edit:\n")
                cursor.execute("SELECT username FROM Users WHERE LOWER(username) = '{}'".format(user.lower()))
                result = cursor.fetchall()

                if(user == '0'):
                    return

                if(len(result) == 1):
                    valid_username = True
                    option = input("\nWhat would you like to edit?\n1) Username\n2) Password\n3) User Type\n4) About Me\n")
                    match(option):
                        case '1':
                            valid_user = False
                                
                            while(valid_user == False):
                                user_name = input("Enter what you want to change your username to:\n")
                                cursor.execute("SELECT username FROM Users WHERE LOWER(username) = '{}'".format(user_name.lower()))
                                result = cursor.fetchall()

                                if(len(result) == 0):
                                    cursor.execute("UPDATE Users SET username = '{}' WHERE LOWER(username) = '{}'".format(user_name, user.lower()))
                                    cursor.execute("UPDATE Review SET username = '{}' WHERE LOWER(username) = '{}'".format(user_name, user.lower()))
                                    conn.commit()
                                    username = user_name
                                    print("\nUsername successfully updated!")
                                    valid_user = True
                                    valid_edit = True
                                    if(user == username):
                                        print("Logging you out...")
                                        login_menu()
                                        break
                                    else:
                                        return
                                else:
                                    print("\nThis username has already been taken!")
                        case '2':
                            valid_pass = False

                            while(valid_pass == False):
                                password = input("Enter your new password:\n")
                                check = input("Re-enter your new password:\n")

                                if(check == password):
                                    cursor.execute("UPDATE Users SET user_password = '{}' WHERE LOWER(username) = '{}'".format(password, user.lower()))
                                    conn.commit()
                                    print("\nPassword successfully updated!")
                                    valid_pass = True
                                    valid_edit = True
                                    if(user == username):
                                        print("Logging you out...")
                                        login_menu()
                                        break
                                    else:
                                        return
                                else:
                                    print("\nPasswords do not match!")
                        case '3':
                            type = input("Enter the updated user type:\n1) Regular User\n2) Librarian\n3) Admin\n")
                            match(type):
                                case '1':
                                    cursor.execute("UPDATE Users SET user_type = '{}' WHERE LOWER(username) = '{}'".format(1, user.lower()))
                                    conn.commit()
                                    print("\nUser type updated successfully!")
                                    valid_edit = True
                                    return
                                case '2':
                                    cursor.execute("UPDATE Users SET user_type = '{}' WHERE LOWER(username) = '{}'".format(2, user.lower()))
                                    conn.commit()
                                    valid_edit = True
                                    return
                                case '3':
                                    cursor.execute("UPDATE Users SET user_type = '{}' WHERE LOWER(username) = '{}'".format(3, user.lower()))
                                    conn.commit()
                                    valid_edit = True
                                    return
                                case _:
                                    print("\nInvalid Input!")

                        case '4':
                            bio = input("Enter your new about me (character limit of 200):\n")

                            if(len(bio) > 200):
                                print("\nYour about me is too long!")
                                bio = input("\nEnter your new about me (character limit of 200):\n")
                            else:
                                cursor.execute("UPDATE Users SET about_me = '{}' WHERE LOWER(username) = '{}'".format(bio, user.lower()))
                                conn.commit()
                                print("\nAbout Me has been successfully updated!")
                                return
                        case _:
                            print("\nInvalid Input!")
                else:
                    print("\nUser does not exist!")

def delete_artist():
    clear_terminal()
    artist = input("Enter Artist Name: ").lower()
    if artist != 0 and artist != '':
        cursor.execute("SELECT artist_name FROM Artist_Band WHERE LOWER(artist_name) = '{}'".format(artist))
        if (cursor.fetchone() != None):
            cursor.execute("SELECT release_id FROM Releases WHERE LOWER(main_artist) = '{}'".format(artist))
            releasesToDelete = cursor.fetchall()
            cursor.execute("SELECT song_name, release_id FROM Song WHERE LOWER(featured_artist) = '{}'".format(artist))
            featuredInfo = cursor.fetchall()
            
            # Delete Reviews
            for entry in releasesToDelete:
                cursor.execute("DELETE FROM Review WHERE release_id = {}".format(*entry))
            for entry in featuredInfo:
                cursor.execute("DELETE FROM Review WHERE song_name = '{0}' AND release_id = {1}".format(*entry))

            # Delete Songs
            for entry in releasesToDelete:
                cursor.execute("DELETE FROM Song WHERE release_id = {}".format(*entry))
            cursor.execute("DELETE FROM Song WHERE LOWER(featured_artist) = '{}'".format(artist))

            # Delete Releases
            cursor.execute("DELETE FROM Releases WHERE LOWER(main_artist) = '{}'".format(artist))

            # Delete Favorites
            cursor.execute("DELETE FROM Favorite_Artists WHERE LOWER(artist_name) = '{}'".format(artist))

            # Delete Artist
            cursor.execute("DELETE FROM Artist_Band WHERE LOWER(artist_name) = '{}'".format(artist))

            clear_terminal()
            conn.commit()
            print('All Artist Data Deleted')
        else:
            print('Artist not found')
        input('(0) Exit: ')
    print('Returning to previous menu...')

def delete_release():
    clear_terminal()
    release = input('Enter Release ID: ')
    if release != 0 and release != '':
        cursor.execute("SELECT release_id FROM Releases WHERE release_id = {}".format(release))
        if(cursor.fetchone() != None):
            # Delete Reviews
            cursor.execute("DELETE FROM Review WHERE release_id = {}".format(release))

            # Delete Songs
            cursor.execute("DELETE FROM Song WHERE release_id = {}".format(release))
            
            # Delete Release
            cursor.execute("DELETE FROM Releases WHERE release_id = {}".format(release))

            clear_terminal()
            conn.commit()
            print('All Release Data Deleted')
        else:
            print('Release not found')
        input('(0) Exit: ')
    print('Returning to previous menu...')

def delete_song():
    clear_terminal()
    release = input('Enter Release ID: ')
    song = input('Enter Song Title: ').lower()
    if (release != 0 and release != '') and (song != 0 and song != ''):
        cursor.execute("SELECT song_name FROM Song WHERE LOWER(song_name) = {} AND release_id = {}".format(song, release))
        if(cursor.fetchone() != None):
            # Delete Review
            cursor.execute("DELETE FROM Review WHERE LOWER(song_name) = {} AND release_id = {}".format(song, release))

            # Delete Song
            cursor.execute("DELETE FROM Song WHERE LOWER(song_name) = {} AND release_id = {}".format(song, release))
        
            clear_terminal()
            conn.commit()
            print('All Song Data Deleted')
        else:
            print('Song not found')
        input('(0) Exit:')
    print('Returning to previous menu...')

def delete_review():
    clear_terminal()
    global usertype
    global username

    clear_terminal()
    match(usertype):
        case 3:
            user = input('Enter Username: ').lower()
            review = input('Enter Review ID: ')
        case _:
            user = username.lower()
            review = input('Enter Review ID: ')
    if (user != 0 and user != '') and (review != 0 and review != ''):
        cursor.execute("SELECT review_id FROM Review WHERE LOWER(username) = '{}' AND review_id = {}".format(user, review))
        if(cursor.fetchone() != None):
            # Delete Review
            cursor.execute("DELETE FROM Review WHERE LOWER(username) = '{}' AND review_id = {}".format(user, review))
            ### Add iteration through length of reviews to update IDs after deletion
            
            clear_terminal()
            conn.commit()
            print('Review Deleted')
        else:
            print('Review not found')
        input('(0) Exit:')
    print('Returning to previous menu...')

def delete_user():
    clear_terminal()
    global usertype
    global username

    clear_terminal()
    match(usertype):
        case 3:
            user = input('Enter Username: ').lower()
            self_check = 'Y'
        case _:
            user = username.lower()
            self_check = input('Are you sure you want to delete your account? (y/n): ')

    if (user != 0 and user != '' and (self_check == 'y' or self_check == 'Y')):
        cursor.execute("SELECT username FROM Users WHERE LOWER(username) = '{}'".format(user))
        if(cursor.fetchone() != None):
            # Delete Reviews
            cursor.execute("DELETE FROM Review WHERE LOWER(username) = '{}'".format(user))

            # Delete Favorite Artist Listing
            cursor.execute("DELETE FROM Favorite_Artists WHERE LOWER(username) = '{}'".format(user))

            # Delete User
            cursor.execute("DELETE FROM Users WHERE LOWER(username) = '{}'".format(user))
            
            clear_terminal()
            conn.commit()
            print('All User Data Deleted')
        else:
            print('User not found')
        input('(0) Exit:')
    print('Returning to previous menu...')

#Count release amt of select artist
def count_releases(artist):
    cursor.execute("SELECT COUNT(*) FROM Releases WHERE LOWER(main_artist) = ?", (artist,))
    count = cursor.fetchone()[0]
    return count

#Count song amt of select release
def count_songs(release):
    cursor.execute("SELECT COUNT(*) FROM Song WHERE release_id = ?", (release,))
    count = cursor.fetchone()[0]
    return count

def calc_avg_rating(review_ID):
    global username
    avg_rating = 0
    cursor.execute("SELECT song_name, release_id, rating FROM Review WHERE username = ? AND review_id = ?", (username, review_ID,))
    result = cursor.fetchall()

    if(result[0][0] == None):
        release_ID = result[0][1]
        cursor.execute("SELECT rating FROM Review WHERE release_id = ?", (release_ID,))
        ratings = cursor.fetchall()
        
        for row in ratings:
            for rate in row:
                avg_rating += int(rate)
                
        avg_rating = (avg_rating / len(ratings))
        
        cursor.execute("UPDATE Releases SET avg_rating = ? WHERE release_id = ?", (avg_rating, release_ID,))
        conn.commit()
    else:
        song_name = result[0][0]
        cursor.execute("SELECT rating FROM Review WHERE song_name = ?", (song_name,))
        ratings = cursor.fetchall()

        for row in ratings:
            for rate in row:
                avg_rating += int(rate)
        avg_rating = (avg_rating / len(ratings))

        cursor.execute("UPDATE Song SET avg_rating = ? WHERE song_name = ?", (avg_rating, song_name,))
        conn.commit()
    return

def generate_ID(table_name):
    match(table_name):
        case "Releases":
            cursor.execute("SELECT MAX(release_id) FROM Releases")
            result = cursor.fetchone()[0]
            if isinstance(result, int):
                id_generated = (result + 1)
            else:
                id_generated = 1

            return id_generated
        case "Review":
            cursor.execute("SELECT MAX(review_id) FROM Review WHERE username = ?", (username,))
            result = cursor.fetchone()[0]
            if isinstance(result, int):
                id_generated = (result + 1)
            else:
                id_generated = 1

            return id_generated
        case _:
            print("\nInvalid Table!")
            return

def display_user_reviews(user_name):
    cursor.execute("SELECT review_id, song_name, release_id, review_description, rating, review_date, review_time FROM Review WHERE LOWER(username) = '{}'".format(user_name.lower()))
    result = cursor.fetchall()
    table = tabulate(result, headers=['Review ID', 'Song','Release', 'Description', 'Rating', 'Date', 'Time'])
    if(len(result) == 0):
        print("none")
    else:
        print(table)
        input('(0) Exit: ')
    return