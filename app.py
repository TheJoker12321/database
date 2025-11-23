import  mysql.connector
cnx = mysql.connector.connect(
    user="root",
    password="",
    host="127.0.0.1",
    database="school"
)

print("connected, server version: ", cnx.get_server_info())

