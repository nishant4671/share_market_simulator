#!/usr/bin/env python3
"""Test PostgreSQL connection"""

import psycopg2
import time

print("Testing PostgreSQL connection...")
print("=" * 60)

# Try multiple times as the database might still be initializing
for attempt in range(3):
    try:
        # Connect as trader user (the configured user in docker-compose)
        conn = psycopg2.connect(
            host='localhost',
            port=5432,
            database='market_mastermind',
            user='trader',
            password='trader123'
        )
        print("✅ Connected to PostgreSQL successfully!")
        
        cur = conn.cursor()
        
        # Check PostgreSQL version
        cur.execute('SELECT version();')
        version = cur.fetchone()[0]
        print(f"   Version: {version.split(',')[0]}")
        
        # List all users
        cur.execute('SELECT usename FROM pg_user;')
        users = cur.fetchall()
        print(f"   Database users: {[u[0] for u in users]}")
        
        # Check if 'trader' user exists
        cur.execute("SELECT EXISTS(SELECT 1 FROM pg_user WHERE usename = 'trader');")
        trader_exists = cur.fetchone()[0]
        if trader_exists:
            print("   ✅ 'trader' user exists")
            # Try to connect as trader
            cur.close()
            conn.close()
            
            try:
                trader_conn = psycopg2.connect(
                    host='localhost',
                    port=5432,
                    database='market_mastermind',
                    user='trader',
                    password='trader123'
                )
                print("✅ Can connect as 'trader' user")
                trader_conn.close()
            except psycopg2.OperationalError as e:
                print(f"❌ Cannot connect as trader: {e}")
        else:
            print("   ⚠️ 'trader' user does not exist - needs to be created")
            print("\nTo fix: Run the following SQL in the container:")
            print("  CREATE USER trader WITH PASSWORD 'trader123';")
            print("  GRANT ALL PRIVILEGES ON DATABASE market_mastermind TO trader;")
        
        break
        
    except psycopg2.OperationalError as e:
        if attempt < 2:
            print(f"   Attempt {attempt+1} failed: {e}")
            print(f"   Retrying in 2 seconds...")
            time.sleep(2)
        else:
            print(f"❌ Connection failed after 3 attempts: {e}")
