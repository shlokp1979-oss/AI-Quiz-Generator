import pymysql

# This lets Django use PyMySQL instead of mysqlclient.
# mysqlclient is harder to install on Windows.
pymysql.install_as_MySQLdb()
