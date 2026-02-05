"""
🔐 Secure Database Connection
Environment-based secure database configuration for Tawuniya
"""

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.pool import QueuePool
import logging

# Load environment variables
load_dotenv()

class SecureDatabase:
    """
    Secure database connection manager using environment variables.
    Implements connection pooling and secure credential handling.
    """
    
    def __init__(self):
        """Initialize secure database connection"""
        self.host = os.getenv('DATABASE_HOST', 'localhost')
        self.database = os.getenv('DATABASE_NAME', 'Vercept_ai')
        self.user = os.getenv('DATABASE_USER', 'postgres')
        self.password = os.getenv('DATABASE_PASSWORD', '')
        self.port = os.getenv('DATABASE_PORT', '5432')
        
        self._engine = None
        self._logger = logging.getLogger('SecureDatabase')
    
    def get_connection_string(self, mask_password: bool = False) -> str:
        """
        Get database connection string.
        
        Args:
            mask_password: If True, mask password for logging
            
        Returns:
            PostgreSQL connection string
        """
        password = '****' if mask_password else self.password
        return f"postgresql://{self.user}:{password}@{self.host}:{self.port}/{self.database}"
    
    def get_secure_connection(self):
        """
        Get SQLAlchemy engine with connection pooling.
        
        Returns:
            SQLAlchemy Engine instance
        """
        if self._engine is None:
            try:
                self._engine = create_engine(
                    self.get_connection_string(),
                    poolclass=QueuePool,
                    pool_size=5,
                    max_overflow=10,
                    pool_timeout=30,
                    pool_recycle=1800,  # Recycle connections after 30 minutes
                    echo=False  # Set to True for SQL debugging
                )
                self._logger.info(f"Database connection established: {self.get_connection_string(mask_password=True)}")
            except Exception as e:
                self._logger.error(f"Database connection failed: {str(e)}")
                raise
        
        return self._engine
    
    def test_connection(self) -> bool:
        """
        Test database connection.
        
        Returns:
            True if connection successful, False otherwise
        """
        try:
            engine = self.get_secure_connection()
            with engine.connect() as conn:
                result = conn.execute(text("SELECT 1"))
                return result.fetchone() is not None
        except Exception as e:
            self._logger.error(f"Connection test failed: {str(e)}")
            return False
    
    def get_schema_tables(self, schema: str = 'raw_data') -> list:
        """
        Get list of tables in a schema.
        
        Args:
            schema: Database schema name
            
        Returns:
            List of table names
        """
        try:
            engine = self.get_secure_connection()
            with engine.connect() as conn:
                result = conn.execute(text(f"""
                    SELECT table_name 
                    FROM information_schema.tables 
                    WHERE table_schema = '{schema}'
                """))
                return [row[0] for row in result.fetchall()]
        except Exception as e:
            self._logger.error(f"Failed to get tables: {str(e)}")
            return []
    
    def close(self):
        """Close database connection pool"""
        if self._engine:
            self._engine.dispose()
            self._engine = None
            self._logger.info("Database connection closed")


# Singleton instance
_db_instance = None

def get_database() -> SecureDatabase:
    """Get singleton database instance"""
    global _db_instance
    if _db_instance is None:
        _db_instance = SecureDatabase()
    return _db_instance
