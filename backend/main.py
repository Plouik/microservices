from flask import Flask
import os, psycopg2
import time
import consul

time.sleep(1)

app = Flask(__name__)
c = consul.Consul(host='consul', port=8500)
c.agent.service.register(
    name='backend',
    address='backend',
    port=os.getenv('PORT_BACKEND', 80),
    service_id=os.getenv('HOSTNAME')
)

@app.route("/db", methods=['GET'])
def get_db():
	return ' '.join(map(str, get_records()))

def get_db_cursor():
  pg_connection_dict = {
    'dbname': c.kv.get('POSTGRES_DB')[1]["Value"].decode('utf-8'),
    'user': c.kv.get('POSTGRES_USER')[1]["Value"].decode('utf-8'),
    'password': c.kv.get('POSTGRES_PASSWORD')[1]["Value"].decode('utf-8'),
    'host': c.kv.get('POSTGRES_HOST')[1]["Value"].decode('utf-8')
	}
  print(pg_connection_dict)
  connection = psycopg2.connect(**pg_connection_dict)
  return connection.cursor()

def get_records():
  cursor=get_db_cursor()
  query=f"SELECT * FROM {os.getenv('POSTGRES_TABLE', 'Please set POSTGRES_TABLE')};"
  cursor.execute(query)
  return cursor.fetchall()


if __name__ == '__main__':
	app.run(host='0.0.0.0', port=os.getenv('PORT_BACKEND', 80))
