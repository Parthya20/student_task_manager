import mysql.connector

# def get_database_connection():
#     connection = mysql.connector.connect(
#         host='gateway01.ap-southeast-1.prod.aws.tidbcloud.com',
#         user='3peDaa3HPeruZTq.root',
#         password='apHd9JIyDBHrZLb2',
#         database='student_task_manager',
#         port=4000
#     )

#     return connection  




def get_database_connection():
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Pass123',
        database='student_task_manager'
    )

    return connection  