from db.connection import get_connection
from db.load_csv import load_csv_into_db
from db.queries import *

cnx = get_connection()


while True:
    choice = input("""
                    Choose option: 
                    1. load data to database
                    2. Search Records by Institution Name
                    3. Search Records by Course Name
                    4. Find Most Common Course
                    5. Find Least Common Course
                    6. Show Course Count per District
                    7. Free SQL Query (SELECT)
                    """)
    match choice:
        case "1":
            load_csv_into_db(cnx)

        case "2":
            search_by_institution(cnx)

        case "3":
            search_by_course_name(cnx)

        case "4":
            most_common_course(cnx)

        case "5":
            least_common_course(cnx)

        case "6":
            show_per_district(cnx)

        case "7":
            free_query(cnx)



