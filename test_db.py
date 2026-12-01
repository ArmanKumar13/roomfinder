
import mysql.connector
import configold2

try:
    connection = mysql.connector.connect(
        host=configold2.MYSQL_HOST,
        port=int(configold2.MYSQL_PORT),
        user=configold2.MYSQL_USER,
        password=configold2.MYSQL_PASSWORD,
        database=configold2.MYSQL_DB,
        ssl_ca=configold2.MYSQL_SSL_CA,
        ssl_verify_cert=True,
        ssl_verify_identity=True
    )

    print("Database connection successful!")
    print("Connected database:", configold2.MYSQL_DB)

    connection.close()

except Exception as e:
    print("Database connection failed:", e)
