# app/alerts.py
from app.models import SecurityAlert, db
from datetime import datetime

class AlertManager:
    def create_alert(self, title, description, severity, source):
        """Create a new security alert"""
        alert = SecurityAlert(
            title=title,
            description=description,
            severity=severity,
            source=source,
            timestamp=datetime.utcnow()
        )
        
        db.session.add(alert)
        db.session.commit()
        
        # Here you would add actual notifications:
        # - Email alerts
        # - Slack webhooks  
        # - SMS notifications
        
        return alert
    
    def get_alerts(self, limit=50, severity=None):
        """Retrieve security alerts with optional filtering"""
        query = SecurityAlert.query.order_by(SecurityAlert.timestamp.desc())
        
        if severity:
            query = query.filter_by(severity=severity)
            
        return query.limit(limit).all()

# Global alert manager
alert_manager = AlertManager()