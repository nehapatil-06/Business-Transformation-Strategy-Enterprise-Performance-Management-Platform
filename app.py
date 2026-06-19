"""
Business Transformation Strategy & Enterprise Performance Management Platform
Main Application File
Enterprise-grade Flask application with complete functionality
"""

from flask import Flask, render_template, redirect, url_for, request, flash, session, jsonify, send_file
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
import os
import pandas as pd
from io import BytesIO
import json

from models import db, User, StrategicGoal, TransformationInitiative, KPI, Revenue, Expense, Employee, Customer, Risk, SWOT, GapAnalysis, Notification, AuditLog, OperationalMetric, Recommendation

# Initialize Flask App
app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///business_transformation.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize Database
db.init_app(app)

# Initialize Login Manager
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Please log in to access this page.'


@login_manager.user_loader
def load_user(user_id):
    """Load user for Flask-Login"""
    return User.query.get(int(user_id))


# ==================== Authentication Routes ====================

@app.route('/')
def index():
    """Redirect to login or dashboard based on authentication status"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page with authentication"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        remember = request.form.get('remember')
        
        user = User.query.filter_by(email=email).first()
        
        if user and user.check_password(password):
            if user.status != 'Active':
                flash('Your account is not active. Please contact administrator.', 'danger')
                return redirect(url_for('login'))
            
            login_user(user, remember=remember if remember else False)
            
            # Log the login
            audit_log = AuditLog(
                user_id=user.id,
                action='User Login',
                details=f'User {user.email} logged in successfully',
                ip_address=request.remote_addr
            )
            db.session.add(audit_log)
            db.session.commit()
            
            # Redirect to next page or dashboard
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('dashboard'))
        else:
            flash('Invalid email or password', 'danger')
    
    return render_template('auth/login.html')


@app.route('/logout')
@login_required
def logout():
    """Logout user"""
    # Log the logout
    audit_log = AuditLog(
        user_id=current_user.id,
        action='User Logout',
        details=f'User {current_user.email} logged out',
        ip_address=request.remote_addr
    )
    db.session.add(audit_log)
    db.session.commit()
    
    logout_user()
    flash('You have been logged out successfully', 'success')
    return redirect(url_for('login'))


@app.route('/forgot_password', methods=['GET', 'POST'])
def forgot_password():
    """Forgot password page"""
    if request.method == 'POST':
        email = request.form.get('email')
        user = User.query.filter_by(email=email).first()
        
        if user:
            # In production, send email with reset link
            flash('Password reset link has been sent to your email', 'success')
        else:
            flash('No account found with this email', 'danger')
        
        return redirect(url_for('login'))
    
    return render_template('auth/forgot_password.html')


# ==================== Dashboard Routes ====================

@app.route('/dashboard')
@login_required
def dashboard():
    """Main executive dashboard"""
    # Calculate dashboard metrics
    total_revenue = db.session.query(db.func.sum(Revenue.amount)).filter(Revenue.year == 2024).scalar() or 0
    total_expenses = db.session.query(db.func.sum(Expense.amount)).filter(Expense.year == 2024).scalar() or 0
    total_profit = total_revenue - total_expenses
    
    active_initiatives = TransformationInitiative.query.filter(
        TransformationInitiative.status.in_(['In Progress', 'Not Started'])
    ).count()
    
    strategic_goals = StrategicGoal.query.count()
    avg_productivity = db.session.query(db.func.avg(Employee.productivity_score)).scalar() or 0
    avg_satisfaction = db.session.query(db.func.avg(Customer.satisfaction_score)).scalar() or 0
    
    # Calculate risk index
    risks = Risk.query.all()
    if risks:
        risk_index = sum(r.risk_score for r in risks) / len(risks)
    else:
        risk_index = 0
    
    # Get recent notifications
    notifications = Notification.query.order_by(Notification.created_at.desc()).limit(5).all()
    
    # Get goal progress data
    goals = StrategicGoal.query.all()
    goal_progress = [{'name': g.goal_name, 'progress': g.progress_percentage} for g in goals]
    
    # Get initiative progress data
    initiatives = TransformationInitiative.query.all()
    initiative_progress = [{'name': i.initiative_name, 'progress': i.progress_percentage} for i in initiatives]
    
    # Get revenue trend data
    revenue_data = db.session.query(
        Revenue.month, db.func.sum(Revenue.amount)
    ).filter(Revenue.year == 2024).group_by(Revenue.month).all()
    revenue_trend = [{'month': r[0], 'amount': r[1]} for r in revenue_data]
    
    # Get expense breakdown
    expense_data = db.session.query(
        Expense.category, db.func.sum(Expense.amount)
    ).filter(Expense.year == 2024).group_by(Expense.category).all()
    expense_breakdown = [{'category': e[0], 'amount': e[1]} for e in expense_data]
    
    # Generate executive summary
    summary = generate_executive_summary(total_revenue, total_profit, avg_satisfaction, avg_productivity)
    
    return render_template('dashboard/index.html',
                         total_revenue=total_revenue,
                         total_profit=total_profit,
                         total_expenses=total_expenses,
                         active_initiatives=active_initiatives,
                         strategic_goals=strategic_goals,
                         avg_productivity=avg_productivity,
                         avg_satisfaction=avg_satisfaction,
                         risk_index=risk_index,
                         notifications=notifications,
                         goal_progress=goal_progress,
                         initiative_progress=initiative_progress,
                         revenue_trend=revenue_trend,
                         expense_breakdown=expense_breakdown,
                         summary=summary)


def generate_executive_summary(revenue, profit, satisfaction, productivity):
    """Generate executive summary insights"""
    insights = []
    
    if revenue > 0:
        insights.append(f"Total Revenue for 2024: ${revenue:,.2f}")
    
    if profit > 0:
        insights.append(f"Total Profit: ${profit:,.2f}")
    
    if satisfaction > 80:
        insights.append("Customer satisfaction is performing well above target.")
    elif satisfaction < 75:
        insights.append("Customer satisfaction has declined and requires attention.")
    
    if productivity > 80:
        insights.append("Employee productivity is excellent.")
    elif productivity < 75:
        insights.append("Employee productivity needs improvement.")
    
    return insights


# ==================== Strategic Goals Routes ====================

@app.route('/strategic_goals')
@login_required
def strategic_goals():
    """Strategic Goals management page"""
    goals = StrategicGoal.query.all()
    return render_template('modules/strategic_goals.html', goals=goals)


@app.route('/strategic_goals/create', methods=['GET', 'POST'])
@login_required
def create_strategic_goal():
    """Create new strategic goal"""
    if request.method == 'POST':
        goal = StrategicGoal(
            goal_name=request.form.get('goal_name'),
            description=request.form.get('description'),
            owner=request.form.get('owner'),
            target_value=float(request.form.get('target_value', 0)),
            actual_value=float(request.form.get('actual_value', 0)),
            progress_percentage=float(request.form.get('progress_percentage', 0)),
            start_date=datetime.strptime(request.form.get('start_date'), '%Y-%m-%d').date() if request.form.get('start_date') else None,
            end_date=datetime.strptime(request.form.get('end_date'), '%Y-%m-%d').date() if request.form.get('end_date') else None,
            status=request.form.get('status', 'Not Started')
        )
        
        db.session.add(goal)
        db.session.commit()
        
        # Log the action
        audit_log = AuditLog(
            user_id=current_user.id,
            action='Create Strategic Goal',
            details=f'Created strategic goal: {goal.goal_name}',
            ip_address=request.remote_addr
        )
        db.session.add(audit_log)
        db.session.commit()
        
        flash('Strategic goal created successfully', 'success')
        return redirect(url_for('strategic_goals'))
    
    return render_template('modules/create_strategic_goal.html')


@app.route('/strategic_goals/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit_strategic_goal(id):
    """Edit strategic goal"""
    goal = StrategicGoal.query.get_or_404(id)
    
    if request.method == 'POST':
        goal.goal_name = request.form.get('goal_name')
        goal.description = request.form.get('description')
        goal.owner = request.form.get('owner')
        goal.target_value = float(request.form.get('target_value', 0))
        goal.actual_value = float(request.form.get('actual_value', 0))
        goal.progress_percentage = float(request.form.get('progress_percentage', 0))
        goal.start_date = datetime.strptime(request.form.get('start_date'), '%Y-%m-%d').date() if request.form.get('start_date') else None
        goal.end_date = datetime.strptime(request.form.get('end_date'), '%Y-%m-%d').date() if request.form.get('end_date') else None
        goal.status = request.form.get('status', 'Not Started')
        goal.updated_at = datetime.utcnow()
        
        db.session.commit()
        
        # Log the action
        audit_log = AuditLog(
            user_id=current_user.id,
            action='Edit Strategic Goal',
            details=f'Updated strategic goal: {goal.goal_name}',
            ip_address=request.remote_addr
        )
        db.session.add(audit_log)
        db.session.commit()
        
        flash('Strategic goal updated successfully', 'success')
        return redirect(url_for('strategic_goals'))
    
    return render_template('modules/edit_strategic_goal.html', goal=goal)


@app.route('/strategic_goals/<int:id>/delete', methods=['POST'])
@login_required
def delete_strategic_goal(id):
    """Delete strategic goal"""
    goal = StrategicGoal.query.get_or_404(id)
    
    # Log the action
    audit_log = AuditLog(
        user_id=current_user.id,
        action='Delete Strategic Goal',
        details=f'Deleted strategic goal: {goal.goal_name}',
        ip_address=request.remote_addr
    )
    db.session.add(audit_log)
    
    db.session.delete(goal)
    db.session.commit()
    
    flash('Strategic goal deleted successfully', 'success')
    return redirect(url_for('strategic_goals'))


# ==================== Transformation Initiatives Routes ====================

@app.route('/transformation_initiatives')
@login_required
def transformation_initiatives():
    """Transformation Initiatives management page"""
    initiatives = TransformationInitiative.query.all()
    return render_template('modules/transformation_initiatives.html', initiatives=initiatives)


@app.route('/transformation_initiatives/create', methods=['GET', 'POST'])
@login_required
def create_transformation_initiative():
    """Create new transformation initiative"""
    if request.method == 'POST':
        initiative = TransformationInitiative(
            initiative_name=request.form.get('initiative_name'),
            description=request.form.get('description'),
            owner=request.form.get('owner'),
            budget=float(request.form.get('budget', 0)),
            actual_cost=float(request.form.get('actual_cost', 0)),
            benefit_target=float(request.form.get('benefit_target', 0)),
            benefit_achieved=float(request.form.get('benefit_achieved', 0)),
            status=request.form.get('status', 'Not Started'),
            risk_level=request.form.get('risk_level', 'Medium'),
            progress_percentage=float(request.form.get('progress_percentage', 0)),
            start_date=datetime.strptime(request.form.get('start_date'), '%Y-%m-%d').date() if request.form.get('start_date') else None,
            end_date=datetime.strptime(request.form.get('end_date'), '%Y-%m-%d').date() if request.form.get('end_date') else None
        )
        
        db.session.add(initiative)
        db.session.commit()
        
        # Log the action
        audit_log = AuditLog(
            user_id=current_user.id,
            action='Create Transformation Initiative',
            details=f'Created transformation initiative: {initiative.initiative_name}',
            ip_address=request.remote_addr
        )
        db.session.add(audit_log)
        db.session.commit()
        
        flash('Transformation initiative created successfully', 'success')
        return redirect(url_for('transformation_initiatives'))
    
    return render_template('modules/create_transformation_initiative.html')


@app.route('/transformation_initiatives/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit_transformation_initiative(id):
    """Edit transformation initiative"""
    initiative = TransformationInitiative.query.get_or_404(id)
    
    if request.method == 'POST':
        initiative.initiative_name = request.form.get('initiative_name')
        initiative.description = request.form.get('description')
        initiative.owner = request.form.get('owner')
        initiative.budget = float(request.form.get('budget', 0))
        initiative.actual_cost = float(request.form.get('actual_cost', 0))
        initiative.benefit_target = float(request.form.get('benefit_target', 0))
        initiative.benefit_achieved = float(request.form.get('benefit_achieved', 0))
        initiative.status = request.form.get('status', 'Not Started')
        initiative.risk_level = request.form.get('risk_level', 'Medium')
        initiative.progress_percentage = float(request.form.get('progress_percentage', 0))
        initiative.start_date = datetime.strptime(request.form.get('start_date'), '%Y-%m-%d').date() if request.form.get('start_date') else None
        initiative.end_date = datetime.strptime(request.form.get('end_date'), '%Y-%m-%d').date() if request.form.get('end_date') else None
        initiative.updated_at = datetime.utcnow()
        
        db.session.commit()
        
        # Log the action
        audit_log = AuditLog(
            user_id=current_user.id,
            action='Edit Transformation Initiative',
            details=f'Updated transformation initiative: {initiative.initiative_name}',
            ip_address=request.remote_addr
        )
        db.session.add(audit_log)
        db.session.commit()
        
        flash('Transformation initiative updated successfully', 'success')
        return redirect(url_for('transformation_initiatives'))
    
    return render_template('modules/edit_transformation_initiative.html', initiative=initiative)


@app.route('/transformation_initiatives/<int:id>/delete', methods=['POST'])
@login_required
def delete_transformation_initiative(id):
    """Delete transformation initiative"""
    initiative = TransformationInitiative.query.get_or_404(id)
    
    # Log the action
    audit_log = AuditLog(
        user_id=current_user.id,
        action='Delete Transformation Initiative',
        details=f'Deleted transformation initiative: {initiative.initiative_name}',
        ip_address=request.remote_addr
    )
    db.session.add(audit_log)
    
    db.session.delete(initiative)
    db.session.commit()
    
    flash('Transformation initiative deleted successfully', 'success')
    return redirect(url_for('transformation_initiatives'))


# ==================== KPI Management Routes ====================

@app.route('/kpi_management')
@login_required
def kpi_management():
    """KPI Management page"""
    kpis = KPI.query.all()
    return render_template('modules/kpi_management.html', kpis=kpis)


@app.route('/kpi_management/create', methods=['GET', 'POST'])
@login_required
def create_kpi():
    """Create new KPI"""
    if request.method == 'POST':
        kpi = KPI(
            kpi_name=request.form.get('kpi_name'),
            department=request.form.get('department'),
            target=float(request.form.get('target', 0)),
            actual=float(request.form.get('actual', 0)),
            performance_score=float(request.form.get('performance_score', 0)),
            status=request.form.get('status', 'Average')
        )
        
        db.session.add(kpi)
        db.session.commit()
        
        # Log the action
        audit_log = AuditLog(
            user_id=current_user.id,
            action='Create KPI',
            details=f'Created KPI: {kpi.kpi_name}',
            ip_address=request.remote_addr
        )
        db.session.add(audit_log)
        db.session.commit()
        
        flash('KPI created successfully', 'success')
        return redirect(url_for('kpi_management'))
    
    return render_template('modules/create_kpi.html')


@app.route('/kpi_management/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit_kpi(id):
    """Edit KPI"""
    kpi = KPI.query.get_or_404(id)
    
    if request.method == 'POST':
        kpi.kpi_name = request.form.get('kpi_name')
        kpi.department = request.form.get('department')
        kpi.target = float(request.form.get('target', 0))
        kpi.actual = float(request.form.get('actual', 0))
        kpi.performance_score = float(request.form.get('performance_score', 0))
        kpi.status = request.form.get('status', 'Average')
        kpi.updated_at = datetime.utcnow()
        
        db.session.commit()
        
        # Log the action
        audit_log = AuditLog(
            user_id=current_user.id,
            action='Edit KPI',
            details=f'Updated KPI: {kpi.kpi_name}',
            ip_address=request.remote_addr
        )
        db.session.add(audit_log)
        db.session.commit()
        
        flash('KPI updated successfully', 'success')
        return redirect(url_for('kpi_management'))
    
    return render_template('modules/edit_kpi.html', kpi=kpi)


@app.route('/kpi_management/<int:id>/delete', methods=['POST'])
@login_required
def delete_kpi(id):
    """Delete KPI"""
    kpi = KPI.query.get_or_404(id)
    
    # Log the action
    audit_log = AuditLog(
        user_id=current_user.id,
        action='Delete KPI',
        details=f'Deleted KPI: {kpi.kpi_name}',
        ip_address=request.remote_addr
    )
    db.session.add(audit_log)
    
    db.session.delete(kpi)
    db.session.commit()
    
    flash('KPI deleted successfully', 'success')
    return redirect(url_for('kpi_management'))


# ==================== Financial Analytics Routes ====================

@app.route('/financial_analytics')
@login_required
def financial_analytics():
    """Financial Analytics dashboard"""
    # Revenue data
    revenue_2023 = db.session.query(db.func.sum(Revenue.amount)).filter(Revenue.year == 2023).scalar() or 0
    revenue_2024 = db.session.query(db.func.sum(Revenue.amount)).filter(Revenue.year == 2024).scalar() or 0
    revenue_growth = ((revenue_2024 - revenue_2023) / revenue_2023 * 100) if revenue_2023 > 0 else 0
    
    # Expense data
    expenses_2024 = db.session.query(db.func.sum(Expense.amount)).filter(Expense.year == 2024).scalar() or 0
    profit = revenue_2024 - expenses_2024
    profit_margin = (profit / revenue_2024 * 100) if revenue_2024 > 0 else 0
    
    # Monthly revenue trend
    monthly_revenue = db.session.query(
        Revenue.month, db.func.sum(Revenue.amount)
    ).filter(Revenue.year == 2024).group_by(Revenue.month).all()
    
    # Expense breakdown by category
    expense_categories = db.session.query(
        Expense.category, db.func.sum(Expense.amount)
    ).filter(Expense.year == 2024).group_by(Expense.category).all()
    
    # Revenue by region
    regional_revenue = db.session.query(
        Revenue.region, db.func.sum(Revenue.amount)
    ).filter(Revenue.year == 2024).group_by(Revenue.region).all()
    
    return render_template('modules/financial_analytics.html',
                         revenue_2023=revenue_2023,
                         revenue_2024=revenue_2024,
                         revenue_growth=revenue_growth,
                         expenses_2024=expenses_2024,
                         profit=profit,
                         profit_margin=profit_margin,
                         monthly_revenue=monthly_revenue,
                         expense_categories=expense_categories,
                         regional_revenue=regional_revenue)


# ==================== Operational Excellence Routes ====================

@app.route('/operational_excellence')
@login_required
def operational_excellence():
    """Operational Excellence dashboard"""
    metrics = OperationalMetric.query.all()
    
    # Calculate aggregate metrics
    avg_efficiency = sum(m.efficiency_score for m in metrics) / len(metrics) if metrics else 0
    avg_cycle_time = sum(m.cycle_time for m in metrics) / len(metrics) if metrics else 0
    total_process_cost = sum(m.process_cost for m in metrics)
    
    return render_template('modules/operational_excellence.html',
                         metrics=metrics,
                         avg_efficiency=avg_efficiency,
                         avg_cycle_time=avg_cycle_time,
                         total_process_cost=total_process_cost)


# ==================== Customer Analytics Routes ====================

@app.route('/customer_analytics')
@login_required
def customer_analytics():
    """Customer Analytics dashboard"""
    customers = Customer.query.all()
    
    # Calculate metrics
    total_customers = len(customers)
    avg_satisfaction = sum(c.satisfaction_score for c in customers) / len(customers) if customers else 0
    total_revenue = sum(c.revenue_contribution for c in customers)
    
    # Customer segmentation
    segments = db.session.query(
        Customer.segment, db.func.count(Customer.id)
    ).group_by(Customer.segment).all()
    
    # Regional distribution
    regions = db.session.query(
        Customer.region, db.func.count(Customer.id)
    ).group_by(Customer.region).all()
    
    return render_template('modules/customer_analytics.html',
                         customers=customers,
                         total_customers=total_customers,
                         avg_satisfaction=avg_satisfaction,
                         total_revenue=total_revenue,
                         segments=segments,
                         regions=regions)


# ==================== Workforce Analytics Routes ====================

@app.route('/workforce_analytics')
@login_required
def workforce_analytics():
    """Workforce Analytics dashboard"""
    employees = Employee.query.filter_by(status='Active').all()
    
    # Calculate metrics
    total_employees = len(employees)
    avg_productivity = sum(e.productivity_score for e in employees) / len(employees) if employees else 0
    total_training_hours = sum(e.training_hours for e in employees)
    avg_salary = sum(e.salary for e in employees) / len(employees) if employees else 0
    
    # Department breakdown
    departments = db.session.query(
        Employee.department, db.func.count(Employee.id)
    ).group_by(Employee.department).all()
    
    return render_template('modules/workforce_analytics.html',
                         employees=employees,
                         total_employees=total_employees,
                         avg_productivity=avg_productivity,
                         total_training_hours=total_training_hours,
                         avg_salary=avg_salary,
                         departments=departments)


# ==================== Risk Management Routes ====================

@app.route('/risk_management')
@login_required
def risk_management():
    """Risk Management dashboard"""
    risks = Risk.query.all()
    
    # Calculate risk metrics
    total_risks = len(risks)
    avg_risk_score = sum(r.risk_score for r in risks) / len(risks) if risks else 0
    
    # Risk by category
    risk_categories = db.session.query(
        Risk.category, db.func.count(Risk.id)
    ).group_by(Risk.category).all()
    
    # Risk by impact
    risk_impacts = db.session.query(
        Risk.impact, db.func.count(Risk.id)
    ).group_by(Risk.impact).all()
    
    return render_template('modules/risk_management.html',
                         risks=risks,
                         total_risks=total_risks,
                         avg_risk_score=avg_risk_score,
                         risk_categories=risk_categories,
                         risk_impacts=risk_impacts)


@app.route('/risk_management/create', methods=['GET', 'POST'])
@login_required
def create_risk():
    """Create new risk"""
    if request.method == 'POST':
        risk = Risk(
            risk_name=request.form.get('risk_name'),
            category=request.form.get('category'),
            impact=request.form.get('impact'),
            probability=request.form.get('probability'),
            risk_score=float(request.form.get('risk_score', 0)),
            mitigation_plan=request.form.get('mitigation_plan'),
            status=request.form.get('status', 'Open')
        )
        
        db.session.add(risk)
        db.session.commit()
        
        flash('Risk created successfully', 'success')
        return redirect(url_for('risk_management'))
    
    return render_template('modules/create_risk.html')


# ==================== SWOT Analysis Routes ====================

@app.route('/swot_analysis')
@login_required
def swot_analysis():
    """SWOT Analysis page"""
    strengths = SWOT.query.filter_by(swot_type='Strengths').all()
    weaknesses = SWOT.query.filter_by(swot_type='Weaknesses').all()
    opportunities = SWOT.query.filter_by(swot_type='Opportunities').all()
    threats = SWOT.query.filter_by(swot_type='Threats').all()
    
    return render_template('modules/swot_analysis.html',
                         strengths=strengths,
                         weaknesses=weaknesses,
                         opportunities=opportunities,
                         threats=threats)


@app.route('/swot_analysis/create', methods=['GET', 'POST'])
@login_required
def create_swot():
    """Create new SWOT item"""
    if request.method == 'POST':
        swot = SWOT(
            swot_type=request.form.get('swot_type'),
            description=request.form.get('description'),
            category=request.form.get('category'),
            priority=request.form.get('priority', 'Medium')
        )
        
        db.session.add(swot)
        db.session.commit()
        
        flash('SWOT item created successfully', 'success')
        return redirect(url_for('swot_analysis'))
    
    return render_template('modules/create_swot.html')


# ==================== Gap Analysis Routes ====================

@app.route('/gap_analysis')
@login_required
def gap_analysis():
    """Gap Analysis dashboard"""
    gaps = GapAnalysis.query.all()
    
    return render_template('modules/gap_analysis.html', gaps=gaps)


@app.route('/gap_analysis/create', methods=['GET', 'POST'])
@login_required
def create_gap():
    """Create new gap analysis"""
    if request.method == 'POST':
        gap = GapAnalysis(
            area=request.form.get('area'),
            current_state=request.form.get('current_state'),
            future_state=request.form.get('future_state'),
            gap_percentage=float(request.form.get('gap_percentage', 0)),
            recommendation=request.form.get('recommendation'),
            priority=request.form.get('priority', 'Medium'),
            status=request.form.get('status', 'Open')
        )
        
        db.session.add(gap)
        db.session.commit()
        
        flash('Gap analysis created successfully', 'success')
        return redirect(url_for('gap_analysis'))
    
    return render_template('modules/create_gap.html')


# ==================== AI Recommendations Routes ====================

@app.route('/ai_recommendations')
@login_required
def ai_recommendations():
    """AI Recommendations page"""
    recommendations = Recommendation.query.order_by(Recommendation.confidence_score.desc()).all()
    
    # Generate new recommendations based on data
    generate_recommendations()
    
    return render_template('modules/ai_recommendations.html', recommendations=recommendations)


def generate_recommendations():
    """Generate AI-based recommendations"""
    # This is a rule-based recommendation engine
    # In production, this would use machine learning models
    
    # Check revenue growth
    revenue_2024 = db.session.query(db.func.sum(Revenue.amount)).filter(Revenue.year == 2024).scalar() or 0
    revenue_2023 = db.session.query(db.func.sum(Revenue.amount)).filter(Revenue.year == 2023).scalar() or 0
    
    if revenue_2024 > 0 and revenue_2023 > 0:
        growth = (revenue_2024 - revenue_2023) / revenue_2023 * 100
        if growth < 10:
            # Create revenue growth recommendation
            existing = Recommendation.query.filter_by(title='Accelerate Revenue Growth').first()
            if not existing:
                rec = Recommendation(
                    category='Revenue Growth',
                    title='Accelerate Revenue Growth',
                    description=f'Revenue growth is at {growth:.1f}%. Consider market expansion and product innovation strategies.',
                    confidence_score=85,
                    priority='High',
                    status='Pending'
                )
                db.session.add(rec)
                db.session.commit()
    
    # Check customer satisfaction
    avg_satisfaction = db.session.query(db.func.avg(Customer.satisfaction_score)).scalar() or 0
    if avg_satisfaction < 80:
        existing = Recommendation.query.filter_by(title='Improve Customer Satisfaction').first()
        if not existing:
            rec = Recommendation(
                category='Customer Retention',
                title='Improve Customer Satisfaction',
                description=f'Customer satisfaction is at {avg_satisfaction:.1f}%. Implement customer experience improvements.',
                confidence_score=80,
                priority='High',
                status='Pending'
            )
            db.session.add(rec)
            db.session.commit()
    
    # Check operational efficiency
    avg_efficiency = db.session.query(db.func.avg(OperationalMetric.efficiency_score)).scalar() or 0
    if avg_efficiency < 85:
        existing = Recommendation.query.filter_by(title='Improve Operational Efficiency').first()
        if not existing:
            rec = Recommendation(
                category='Operational Improvement',
                title='Improve Operational Efficiency',
                description=f'Operational efficiency is at {avg_efficiency:.1f}%. Consider process automation and optimization.',
                confidence_score=82,
                priority='Medium',
                status='Pending'
            )
            db.session.add(rec)
            db.session.commit()


# ==================== Reports Center Routes ====================

@app.route('/reports')
@login_required
def reports():
    """Reports Center page"""
    return render_template('modules/reports.html')


@app.route('/reports/executive')
@login_required
def executive_report():
    """Generate Executive Report"""
    # Gather data for report
    total_revenue = db.session.query(db.func.sum(Revenue.amount)).filter(Revenue.year == 2024).scalar() or 0
    total_expenses = db.session.query(db.func.sum(Expense.amount)).filter(Expense.year == 2024).scalar() or 0
    total_profit = total_revenue - total_expenses
    
    goals = StrategicGoal.query.all()
    initiatives = TransformationInitiative.query.all()
    kpis = KPI.query.all()
    risks = Risk.query.all()
    
    return render_template('modules/executive_report.html',
                         total_revenue=total_revenue,
                         total_expenses=total_expenses,
                         total_profit=total_profit,
                         goals=goals,
                         initiatives=initiatives,
                         kpis=kpis,
                         risks=risks)


@app.route('/reports/export/<report_type>')
@login_required
def export_report(report_type):
    """Export report to Excel or CSV"""
    if report_type == 'executive':
        # Create DataFrame with executive summary data
        data = {
            'Metric': ['Total Revenue', 'Total Expenses', 'Total Profit', 'Active Goals', 'Active Initiatives'],
            'Value': [
                db.session.query(db.func.sum(Revenue.amount)).filter(Revenue.year == 2024).scalar() or 0,
                db.session.query(db.func.sum(Expense.amount)).filter(Expense.year == 2024).scalar() or 0,
                (db.session.query(db.func.sum(Revenue.amount)).filter(Revenue.year == 2024).scalar() or 0) - 
                (db.session.query(db.func.sum(Expense.amount)).filter(Expense.year == 2024).scalar() or 0),
                StrategicGoal.query.count(),
                TransformationInitiative.query.filter(TransformationInitiative.status == 'In Progress').count()
            ]
        }
        df = pd.DataFrame(data)
        
        # Export to Excel
        output = BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df.to_excel(writer, index=False, sheet_name='Executive Summary')
        output.seek(0)
        
        return send_file(output, 
                        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
                        as_attachment=True,
                        download_name='executive_report.xlsx')
    
    flash('Report type not supported', 'danger')
    return redirect(url_for('reports'))


# ==================== Settings Routes ====================

@app.route('/settings')
@login_required
def settings():
    """Settings page"""
    return render_template('modules/settings.html')


@app.route('/settings/profile', methods=['GET', 'POST'])
@login_required
def profile_settings():
    """User profile settings"""
    if request.method == 'POST':
        current_user.full_name = request.form.get('full_name')
        current_user.email = request.form.get('email')
        
        if request.form.get('password'):
            current_user.set_password(request.form.get('password'))
        
        db.session.commit()
        flash('Profile updated successfully', 'success')
        return redirect(url_for('settings'))
    
    return render_template('modules/profile_settings.html')


# ==================== User Management Routes ====================

@app.route('/users')
@login_required
def user_management():
    """User Management page"""
    if current_user.role != 'Super Admin':
        flash('You do not have permission to access this page', 'danger')
        return redirect(url_for('dashboard'))
    
    users = User.query.all()
    return render_template('modules/user_management.html', users=users)


@app.route('/users/create', methods=['GET', 'POST'])
@login_required
def create_user():
    """Create new user"""
    if current_user.role != 'Super Admin':
        flash('You do not have permission to access this page', 'danger')
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        user = User(
            full_name=request.form.get('full_name'),
            email=request.form.get('email'),
            role=request.form.get('role'),
            department=request.form.get('department'),
            status='Active'
        )
        user.set_password(request.form.get('password'))
        
        db.session.add(user)
        db.session.commit()
        
        flash('User created successfully', 'success')
        return redirect(url_for('user_management'))
    
    return render_template('modules/create_user.html')


# ==================== Error Handlers ====================

@app.errorhandler(404)
def not_found_error(error):
    """Handle 404 errors"""
    return render_template('errors/404.html'), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    db.session.rollback()
    return render_template('errors/500.html'), 500


# ==================== Main Entry Point ====================

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
