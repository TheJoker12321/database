def search_by_institution(cnx):
    search = input("print institution that you want to search: ")
    cursor = cnx.cursor()
    cursor.execute(f"""SELECT id, institution, city, course, district, telephone, email 
                   FROM courses 
                   WHERE institution LIKE '%{search}%' 
                   LIMIT 50; """)
    print(cursor.fetchall())
    cursor.close()


def search_by_course_name(cnx):
    course = input("print course that you want to search: ")
    cursor = cnx.cursor()
    cursor.execute(f"""SELECT id, institution, city, course, district, telephone, email 
                       FROM courses 
                       WHERE course LIKE '%{course}%' 
                       LIMIT 50; """)
    print(cursor.fetchall())
    cursor.close()

def most_common_course(cnx):
    cursor = cnx.cursor()
    cursor.execute(f"""SELECT course, COUNT(*) AS num
                       FROM courses
                       GROUP BY course
                       ORDER BY num DESC
                       LIMIT 1;
                       """)
    print(cursor.fetchall())
    cursor.close()

def least_common_course(cnx):
    cursor = cnx.cursor()
    cursor.execute(f"""SELECT course, COUNT(*) AS num
                       FROM courses
                       GROUP BY course
                       ORDER BY num ASC
                       LIMIT 1;
                    """)
    print(cursor.fetchall())
    cursor.close()

def show_per_district(cnx):
    cursor = cnx.cursor()
    cursor.execute(f"""SELECT district, COUNT(*) AS num_courses
                       FROM courses
                       GROUP BY district
                       ORDER BY num_courses DESC;
                    """)
    print(cursor.fetchall())
    cursor.close()

def free_query(cnx):
    query = input("print a query for get info from database: ")
    if not query.strip().upper().startswith("SELECT"):
        raise ValueError("You need to start with select.")
    cursor = cnx.cursor()
    cursor.execute(query)
    print(cursor.fetchall())
    cursor.close()







