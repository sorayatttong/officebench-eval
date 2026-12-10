# -*- coding: utf-8 -*-
"""数据库：sqlalchemy (使用SQLite内存模式)"""
from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///:memory:")
with engine.connect() as conn:
    conn.execute(text("CREATE TABLE test (id INTEGER PRIMARY KEY, name TEXT)"))
    conn.execute(text("INSERT INTO test (name) VALUES ('Alice')"))
    result = conn.execute(text("SELECT * FROM test"))
    print("sqlalchemy result:", result.fetchall())