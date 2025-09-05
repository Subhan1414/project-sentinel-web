# app/reports.py
from app.models import SecurityAlert, AuditLog
from datetime import datetime, timedelta
import json

class ReportGenerator:
    def generate_daily_report(self):
        """Generate daily security report"""
        yesterday = datetime.utcnow() - timedelta(days=1)
        
        # Get data for report
        alerts = SecurityAlert.query.filter(
            SecurityAlert.timestamp >= yesterday
        ).all()
        
        stats = {
            'total_alerts': len(alerts),
            'critical_alerts': len([a for a in alerts if a.severity == 'critical']),
            'high_alerts': len([a for a in alerts if a.severity == 'high']),
            'unique_sources': len(set(a.source for a in alerts))
        }
        
        return {
            'period': 'daily',
            'generated_at': datetime.utcnow().isoformat(),
            'statistics': stats,
            'alerts': [{
                'id': alert.id,
                'title': alert.title,
                'severity': alert.severity,
                'timestamp': alert.timestamp.isoformat()
            } for alert in alerts]
        }

# Global report generator
report_generator = ReportGenerator()