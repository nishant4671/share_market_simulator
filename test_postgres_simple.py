#!/usr/bin/env python3
"""Test PostgreSQL connection without password"""

import psycopg2

try:
    # Try connecting without password (trust mode)
    conn = psycopg2.connect(
        host='localhost',
        port=5432,
        database='market_mastermind',
        user='trader'
    )
    print('✅ PostgreSQL connection successful! (trust mode)')
    
    cur = conn.cursor()
    cur.execute('SELECT table_name FROM information_schema.tables WHERE table_schema = \'public\';')
    tables = cur.fetchall()
    print(f'   Tables created: {[t[0] for t in tables]}')
    
    cur.close()
    conn.close()
    
except Exception as e:
    print(f'❌ Connection failed: {e}')
