# Allow using pymysql as MySQLdb (works on many environments)
try:
    import pymysql
    pymysql.install_as_MySQLdb()
except Exception:
    pass
