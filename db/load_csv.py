import csv


def load_csv_into_db(cnx):
    cursor = cnx.cursor()

    with open("data\courses.csv", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            cursor.execute("""INSERT INTO courses(
                           institution, city, address, course, district, telephone, email) 
                           VALUES 
                           (%s, %s, %s, %s, %s, %s, %s);""" , row)

    cnx.commit()
    cursor.close()
    return cnx









