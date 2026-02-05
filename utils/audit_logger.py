"""
🔐 Tawuniya Audit Logger
SAMA-compliant audit logging system for Decision Intelligence Lab
"""

import os
import json
import logging
from datetime import datetime
from pathlib import Path
import hashlib
import uuid

class TawuniyaAuditLogger:
    """
    SAMA-compliant audit logging system for Tawuniya Insurance.
    Tracks all user actions, data access, and system events.
    """
    
    def __init__(self, log_dir: str = None):
        """Initialize the audit logger"""
        if log_dir is None:
            log_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'logs', 'audit')
        
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(parents=True, exist_ok=True)
        
        # Setup file logger
        self.logger = logging.getLogger('TawuniyaAudit')
        self.logger.setLevel(logging.INFO)
        
        # Daily rotating log file
        log_file = self.log_dir / f"audit_{datetime.now().strftime('%Y%m%d')}.log"
        handler = logging.FileHandler(log_file, encoding='utf-8')
        handler.setFormatter(logging.Formatter(
            '%(asctime)s | %(levelname)s | %(message)s'
        ))
        
        if not self.logger.handlers:
            self.logger.addHandler(handler)
    
    def _generate_event_id(self) -> str:
        """Generate unique event ID"""
        return str(uuid.uuid4())[:8].upper()
    
    def _get_checksum(self, data: dict) -> str:
        """Generate SHA-256 checksum for data integrity"""
        data_str = json.dumps(data, sort_keys=True, default=str)
        return hashlib.sha256(data_str.encode()).hexdigest()[:16]
    
    def log_user_action(self, action: str, user_id: str, details: dict = None):
        """
        Log user action for SAMA compliance.
        
        Args:
            action: Action type (LOGIN, LOGOUT, VIEW_REPORT, EXPORT_DATA, etc.)
            user_id: User identifier
            details: Additional action details
        """
        event = {
            'event_id': self._generate_event_id(),
            'timestamp': datetime.now().isoformat(),
            'event_type': 'USER_ACTION',
            'action': action,
            'user_id': user_id,
            'details': details or {},
            'ip_address': 'localhost',  # In production, get from request
            'session_id': details.get('session_id', 'N/A') if details else 'N/A'
        }
        
        event['checksum'] = self._get_checksum(event)
        
        self.logger.info(json.dumps(event))
        self._write_json_log(event)
        
        return event['event_id']
    
    def log_data_access(self, user_id: str, table_name: str, operation: str, 
                        record_count: int = 0, query: str = None):
        """
        Log data access for compliance tracking.
        
        Args:
            user_id: User accessing data
            table_name: Database table accessed
            operation: SELECT, INSERT, UPDATE, DELETE
            record_count: Number of records affected
            query: SQL query (sanitized)
        """
        event = {
            'event_id': self._generate_event_id(),
            'timestamp': datetime.now().isoformat(),
            'event_type': 'DATA_ACCESS',
            'user_id': user_id,
            'table_name': table_name,
            'operation': operation,
            'record_count': record_count,
            'query_hash': hashlib.md5((query or '').encode()).hexdigest()[:8] if query else None
        }
        
        event['checksum'] = self._get_checksum(event)
        
        self.logger.info(json.dumps(event))
        self._write_json_log(event)
        
        return event['event_id']
    
    def log_security_event(self, event_type: str, user_id: str = None, 
                           severity: str = 'INFO', details: dict = None):
        """
        Log security-related events.
        
        Args:
            event_type: FAILED_LOGIN, SESSION_TIMEOUT, UNAUTHORIZED_ACCESS, etc.
            user_id: User involved (if applicable)
            severity: INFO, WARNING, CRITICAL
            details: Additional details
        """
        event = {
            'event_id': self._generate_event_id(),
            'timestamp': datetime.now().isoformat(),
            'event_type': 'SECURITY',
            'security_event': event_type,
            'user_id': user_id,
            'severity': severity,
            'details': details or {}
        }
        
        event['checksum'] = self._get_checksum(event)
        
        if severity == 'CRITICAL':
            self.logger.critical(json.dumps(event))
        elif severity == 'WARNING':
            self.logger.warning(json.dumps(event))
        else:
            self.logger.info(json.dumps(event))
        
        self._write_json_log(event)
        
        return event['event_id']
    
    def log_system_event(self, event_type: str, component: str, 
                         status: str, details: dict = None):
        """
        Log system events (startup, shutdown, errors).
        
        Args:
            event_type: STARTUP, SHUTDOWN, ERROR, CONFIG_CHANGE
            component: System component name
            status: SUCCESS, FAILURE, WARNING
            details: Additional details
        """
        event = {
            'event_id': self._generate_event_id(),
            'timestamp': datetime.now().isoformat(),
            'event_type': 'SYSTEM',
            'system_event': event_type,
            'component': component,
            'status': status,
            'details': details or {}
        }
        
        event['checksum'] = self._get_checksum(event)
        
        self.logger.info(json.dumps(event))
        self._write_json_log(event)
        
        return event['event_id']
    
    def _write_json_log(self, event: dict):
        """Write event to JSON log file for easy parsing"""
        json_file = self.log_dir / f"audit_{datetime.now().strftime('%Y%m%d')}.json"
        
        # Append to JSON lines file
        with open(json_file, 'a', encoding='utf-8') as f:
            f.write(json.dumps(event, default=str) + '\n')
    
    def get_audit_trail(self, start_date: str = None, end_date: str = None,
                        user_id: str = None, event_type: str = None) -> list:
        """
        Retrieve audit trail for compliance reporting.
        
        Args:
            start_date: Filter start date (YYYY-MM-DD)
            end_date: Filter end date (YYYY-MM-DD)
            user_id: Filter by user
            event_type: Filter by event type
            
        Returns:
            List of audit events
        """
        events = []
        
        for json_file in sorted(self.log_dir.glob('audit_*.json')):
            with open(json_file, 'r', encoding='utf-8') as f:
                for line in f:
                    try:
                        event = json.loads(line.strip())
                        
                        # Apply filters
                        if user_id and event.get('user_id') != user_id:
                            continue
                        if event_type and event.get('event_type') != event_type:
                            continue
                        
                        events.append(event)
                    except json.JSONDecodeError:
                        continue
        
        return events
    
    def generate_sama_report(self, report_date: str = None) -> dict:
        """
        Generate SAMA-compliant audit report.
        
        Args:
            report_date: Date for report (YYYY-MM-DD), defaults to today
            
        Returns:
            SAMA compliance report dictionary
        """
        if report_date is None:
            report_date = datetime.now().strftime('%Y-%m-%d')
        
        events = self.get_audit_trail()
        
        # Filter for report date
        daily_events = [e for e in events if e.get('timestamp', '').startswith(report_date)]
        
        report = {
            'report_id': f"SAMA-{report_date.replace('-', '')}-{self._generate_event_id()}",
            'report_date': report_date,
            'generated_at': datetime.now().isoformat(),
            'company': 'Tawuniya Insurance',
            'system': 'Decision Intelligence Lab',
            'summary': {
                'total_events': len(daily_events),
                'user_actions': len([e for e in daily_events if e.get('event_type') == 'USER_ACTION']),
                'data_access': len([e for e in daily_events if e.get('event_type') == 'DATA_ACCESS']),
                'security_events': len([e for e in daily_events if e.get('event_type') == 'SECURITY']),
                'system_events': len([e for e in daily_events if e.get('event_type') == 'SYSTEM'])
            },
            'security_summary': {
                'failed_logins': len([e for e in daily_events if e.get('security_event') == 'FAILED_LOGIN']),
                'unauthorized_access': len([e for e in daily_events if e.get('security_event') == 'UNAUTHORIZED_ACCESS']),
                'critical_events': len([e for e in daily_events if e.get('severity') == 'CRITICAL'])
            },
            'compliance_status': 'COMPLIANT' if len([e for e in daily_events if e.get('severity') == 'CRITICAL']) == 0 else 'REVIEW_REQUIRED'
        }
        
        return report


# Singleton instance
_audit_logger = None

def get_audit_logger() -> TawuniyaAuditLogger:
    """Get singleton audit logger instance"""
    global _audit_logger
    if _audit_logger is None:
        _audit_logger = TawuniyaAuditLogger()
    return _audit_logger
