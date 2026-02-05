"""
Database Connection Manager for Decision Intelligence Lab (Tawuniya)
"""
import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from typing import Optional, Any, Dict, List
import streamlit as st
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.database_config import get_connection_string, DATABASE_CONFIG


class DatabaseConnection:
    """Database connection manager with connection pooling"""
    
    _instance = None
    _engine = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if self._engine is None:
            self._initialize_engine()
    
    def _initialize_engine(self):
        """Initialize SQLAlchemy engine with connection pooling"""
        try:
            connection_string = get_connection_string()
            self._engine = create_engine(
                connection_string,
                pool_size=5,
                max_overflow=10,
                pool_pre_ping=True,
                pool_recycle=3600
            )
        except Exception as e:
            st.error(f"Database connection error: {str(e)}")
            self._engine = None
    
    @property
    def engine(self):
        """Get SQLAlchemy engine"""
        return self._engine
    
    def get_session(self):
        """Get database session"""
        if self._engine:
            Session = sessionmaker(bind=self._engine)
            return Session()
        return None
    
    def execute_query(self, query: str, params: Optional[Dict] = None) -> pd.DataFrame:
        """Execute SQL query and return DataFrame"""
        try:
            with self._engine.connect() as conn:
                if params:
                    result = pd.read_sql(text(query), conn, params=params)
                else:
                    result = pd.read_sql(text(query), conn)
                return result
        except Exception as e:
            st.error(f"Query execution error: {str(e)}")
            return pd.DataFrame()
    
    def execute_raw(self, query: str, params: Optional[Dict] = None) -> Any:
        """Execute raw SQL query"""
        try:
            with self._engine.begin() as conn:
                if params:
                    result = conn.execute(text(query), params)
                else:
                    result = conn.execute(text(query))
                return result
        except Exception as e:
            st.error(f"Query execution error: {str(e)}")
            return None
    
    def test_connection(self) -> bool:
        """Test database connection"""
        try:
            with self._engine.connect() as conn:
                conn.execute(text("SELECT 1"))
                return True
        except Exception:
            return False


@st.cache_resource
def get_database_connection() -> DatabaseConnection:
    """Get cached database connection"""
    return DatabaseConnection()


def load_data_from_db(table_name: str, schema: str = "raw_data", limit: Optional[int] = None) -> pd.DataFrame:
    """Load data from database table"""
    db = get_database_connection()
    query = f"SELECT * FROM {schema}.{table_name}"
    if limit:
        query += f" LIMIT {limit}"
    return db.execute_query(query)


def get_table_stats(table_name: str, schema: str = "raw_data") -> Dict[str, Any]:
    """Get table statistics"""
    db = get_database_connection()
    query = f"SELECT COUNT(*) as count FROM {schema}.{table_name}"
    result = db.execute_query(query)
    return {"count": result.iloc[0]["count"] if not result.empty else 0}
