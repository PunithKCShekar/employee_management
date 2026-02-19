import psycopg2

POSTGRES_URL = "postgres://postgres.mdsugdckutwpqwdqpano:M2envfuSl2xtfDmG@aws-1-us-east-1.pooler.supabase.com:6543/postgres?sslmode=require"
def get_conn():
    return psycopg2.connect(POSTGRES_URL)
