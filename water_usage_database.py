import sqlite3
from datetime import *

def create_database():
	conn = sqlite3.connect("water_usage.db")
	c = conn.cursor()
		
	c.execute("""CREATE TABLE if not exists usage(
		 date TEXT,
		 meter_value TEXT) """)
		
	conn.commit()
	conn.close()

def add_value(date , value):
	conn = sqlite3.connect("water_usage.db")
	c = conn.cursor()
	
	c.execute("""INSERT INTO usage VALUES (?,?) """, (date,value))
	
	conn.commit()
	conn.close()

#add_value("25-5-19", "1323")

def get_data():
	conn = sqlite3.connect("water_usage.db")
	c = conn.cursor()
	
	c.execute("""SELECT * FROM usage """)
	
	return c.fetchall()
	
#print(get_data())

def delete_data():
	conn = sqlite3.connect("water_usage.db")
	c = conn.cursor()
	
	c.execute("""DELETE FROM usage WHERE rowid = 3 """)
	conn.commit()
	conn.close()

#delete_data()

def get_history():
	conn = sqlite3.connect("water_usage.db")
	c = conn.cursor()
	
	c.execute("""SELECT * FROM usage ORDER BY rowid DESC   """)
	
	return c.fetchall()

#print(get_history())
	

#create_database()