"""
Database Configuration for Decision Intelligence Lab (Tawuniya)
"""
import os
from typing import Dict, Any
from dotenv import load_dotenv

load_dotenv()

# =============================================================================
# DATABASE CONNECTION SETTINGS
# =============================================================================

DATABASE_CONFIG: Dict[str, Any] = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", 5432)),
    "database": os.getenv("DB_NAME", "Vercept_ai"),
    "username": os.getenv("DB_USER", "postgres"),
    "password": os.getenv("DB_PASSWORD", "Verset2025"),
    "schema": os.getenv("DB_SCHEMA", "tawuniya")
}

def get_connection_string() -> str:
    """Generate PostgreSQL connection string"""
    return (
        f"postgresql://{DATABASE_CONFIG['username']}:{DATABASE_CONFIG['password']}"
        f"@{DATABASE_CONFIG['host']}:{DATABASE_CONFIG['port']}/{DATABASE_CONFIG['database']}"
    )

def get_connection_dict() -> Dict[str, Any]:
    """Get connection parameters as dictionary"""
    return {
        "host": DATABASE_CONFIG["host"],
        "port": DATABASE_CONFIG["port"],
        "dbname": DATABASE_CONFIG["database"],
        "user": DATABASE_CONFIG["username"],
        "password": DATABASE_CONFIG["password"]
    }

# Schema names
SCHEMAS = {
    "raw_data": "raw_data",
    "staging": "staging",
    "analytics": "analytics",
    "tawuniya": "tawuniya"
}

# Table names
TABLES = {
    "policies": "insurance_policies",
    "claims": "claims_data",
    "health": "health_metrics",
    "customers": "customers",
    "regions": "saudi_regions"
}
