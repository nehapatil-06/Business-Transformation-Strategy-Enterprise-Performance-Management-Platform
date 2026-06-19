"""
Database Models for Business Transformation Platform
Enterprise-grade SQLAlchemy models with complete schema
"""

from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()


class User(UserMixin, db.Model):
    """
    User model for authentication and role-based access control
    """
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(50), nullable=False, default='Business Analyst')
    department = db.Column(db.String(100))
    status = db.Column(db.String(20), default='Active')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    audit_logs = db.relationship('AuditLog', backref='user', lazy=True)
    
    def set_password(self, password):
        """Hash and set password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Verify password against hash"""
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<User {self.email}>'


class StrategicGoal(db.Model):
    """
    Strategic Goals model for tracking organizational objectives
    """
    __tablename__ = 'strategic_goals'
    
    id = db.Column(db.Integer, primary_key=True)
    goal_name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    owner = db.Column(db.String(100), nullable=False)
    target_value = db.Column(db.Float, default=0)
    actual_value = db.Column(db.Float, default=0)
    progress_percentage = db.Column(db.Float, default=0)
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)
    status = db.Column(db.String(50), default='Not Started')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<StrategicGoal {self.goal_name}>'


class TransformationInitiative(db.Model):
    """
    Transformation Initiatives model for tracking change management projects
    """
    __tablename__ = 'transformation_initiatives'
    
    id = db.Column(db.Integer, primary_key=True)
    initiative_name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    owner = db.Column(db.String(100), nullable=False)
    budget = db.Column(db.Float, default=0)
    actual_cost = db.Column(db.Float, default=0)
    benefit_target = db.Column(db.Float, default=0)
    benefit_achieved = db.Column(db.Float, default=0)
    status = db.Column(db.String(50), default='Not Started')
    risk_level = db.Column(db.String(50), default='Medium')
    progress_percentage = db.Column(db.Float, default=0)
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<TransformationInitiative {self.initiative_name}>'


class KPI(db.Model):
    """
    Key Performance Indicators model for tracking metrics
    """
    __tablename__ = 'kpis'
    
    id = db.Column(db.Integer, primary_key=True)
    kpi_name = db.Column(db.String(200), nullable=False)
    department = db.Column(db.String(100), nullable=False)
    target = db.Column(db.Float, default=0)
    actual = db.Column(db.Float, default=0)
    performance_score = db.Column(db.Float, default=0)
    status = db.Column(db.String(50), default='Average')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<KPI {self.kpi_name}>'


class Revenue(db.Model):
    """
    Revenue model for tracking financial performance
    """
    __tablename__ = 'revenue'
    
    id = db.Column(db.Integer, primary_key=True)
    region = db.Column(db.String(100), nullable=False)
    month = db.Column(db.Integer, nullable=False)
    year = db.Column(db.Integer, nullable=False)
    amount = db.Column(db.Float, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Revenue {self.region} - {self.month}/{self.year}>'


class Expense(db.Model):
    """
    Expense model for tracking costs
    """
    __tablename__ = 'expenses'
    
    id = db.Column(db.Integer, primary_key=True)
    category = db.Column(db.String(100), nullable=False)
    month = db.Column(db.Integer, nullable=False)
    year = db.Column(db.Integer, nullable=False)
    amount = db.Column(db.Float, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Expense {self.category} - {self.month}/{self.year}>'


class Employee(db.Model):
    """
    Employee model for workforce analytics
    """
    __tablename__ = 'employees'
    
    id = db.Column(db.Integer, primary_key=True)
    employee_name = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(100), nullable=False)
    designation = db.Column(db.String(100))
    salary = db.Column(db.Float, default=0)
    productivity_score = db.Column(db.Float, default=0)
    training_hours = db.Column(db.Float, default=0)
    hire_date = db.Column(db.Date)
    status = db.Column(db.String(50), default='Active')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Employee {self.employee_name}>'


class Customer(db.Model):
    """
    Customer model for customer analytics
    """
    __tablename__ = 'customers'
    
    id = db.Column(db.Integer, primary_key=True)
    customer_name = db.Column(db.String(200), nullable=False)
    segment = db.Column(db.String(100), nullable=False)
    region = db.Column(db.String(100), nullable=False)
    revenue_contribution = db.Column(db.Float, default=0)
    satisfaction_score = db.Column(db.Float, default=0)
    acquisition_date = db.Column(db.Date)
    status = db.Column(db.String(50), default='Active')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Customer {self.customer_name}>'


class Risk(db.Model):
    """
    Risk model for risk management
    """
    __tablename__ = 'risks'
    
    id = db.Column(db.Integer, primary_key=True)
    risk_name = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(100), nullable=False)
    impact = db.Column(db.String(50), default='Medium')
    probability = db.Column(db.String(50), default='Medium')
    risk_score = db.Column(db.Float, default=0)
    mitigation_plan = db.Column(db.Text)
    status = db.Column(db.String(50), default='Open')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Risk {self.risk_name}>'


class SWOT(db.Model):
    """
    SWOT Analysis model for strategic planning
    """
    __tablename__ = 'swot'
    
    id = db.Column(db.Integer, primary_key=True)
    swot_type = db.Column(db.String(50), nullable=False)  # Strengths, Weaknesses, Opportunities, Threats
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(100))
    priority = db.Column(db.String(50), default='Medium')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<SWOT {self.swot_type}>'


class GapAnalysis(db.Model):
    """
    Gap Analysis model for identifying performance gaps
    """
    __tablename__ = 'gap_analysis'
    
    id = db.Column(db.Integer, primary_key=True)
    area = db.Column(db.String(200), nullable=False)
    current_state = db.Column(db.Text, nullable=False)
    future_state = db.Column(db.Text, nullable=False)
    gap_percentage = db.Column(db.Float, default=0)
    recommendation = db.Column(db.Text)
    priority = db.Column(db.String(50), default='Medium')
    status = db.Column(db.String(50), default='Open')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<GapAnalysis {self.area}>'


class Notification(db.Model):
    """
    Notification model for user alerts
    """
    __tablename__ = 'notifications'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    message = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(50), default='Unread')
    priority = db.Column(db.String(50), default='Medium')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Notification {self.title}>'


class AuditLog(db.Model):
    """
    Audit Log model for tracking user actions
    """
    __tablename__ = 'audit_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    action = db.Column(db.String(200), nullable=False)
    details = db.Column(db.Text)
    ip_address = db.Column(db.String(50))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<AuditLog {self.action}>'


class OperationalMetric(db.Model):
    """
    Operational Metrics model for operational excellence
    """
    __tablename__ = 'operational_metrics'
    
    id = db.Column(db.Integer, primary_key=True)
    process_name = db.Column(db.String(200), nullable=False)
    process_cost = db.Column(db.Float, default=0)
    cycle_time = db.Column(db.Float, default=0)
    efficiency_score = db.Column(db.Float, default=0)
    department = db.Column(db.String(100))
    status = db.Column(db.String(50), default='Active')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<OperationalMetric {self.process_name}>'


class Recommendation(db.Model):
    """
    AI Recommendations model for intelligent insights
    """
    __tablename__ = 'recommendations'
    
    id = db.Column(db.Integer, primary_key=True)
    category = db.Column(db.String(100), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    confidence_score = db.Column(db.Float, default=0)
    priority = db.Column(db.String(50), default='Medium')
    status = db.Column(db.String(50), default='Pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Recommendation {self.title}>'
