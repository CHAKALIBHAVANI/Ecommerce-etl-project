import sqlalchemy

def load_to_postgres(df):
    engine  = sqlalchemy.create_engine('postgresql://postgres:Sneha@16localhost:5432/ecommerce')
    df.to_sql('orders', engine, if_exits='replace',index=False)