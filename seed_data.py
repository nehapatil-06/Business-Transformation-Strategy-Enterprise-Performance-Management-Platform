"""
Seed Data Generator for Business Transformation Platform
Populates database with realistic sample data for demonstration
"""

from datetime import datetime, timedelta, date
import random
from app import app, db
from models import (
    User, StrategicGoal, TransformationInitiative, KPI, Revenue, Expense,
    Employee, Customer, Risk, SWOT, GapAnalysis, Notification,
    AuditLog, OperationalMetric, Recommendation
)


def seed_users():
    """Create sample users with different roles"""
    users_data = [
        {
            'full_name': 'John Anderson',
            'email': 'admin@company.com',
            'password': 'admin123',
            'role': 'Super Admin',
            'department': 'Executive',
            'status': 'Active'
        },
        {
            'full_name': 'Sarah Mitchell',
            'email': 'ceo@company.com',
            'password': 'ceo123',
            'role': 'CEO',
            'department': 'Executive',
            'status': 'Active'
        },
        {
            'full_name': 'Michael Chen',
            'email': 'cfo@company.com',
            'password': 'cfo123',
            'role': 'CFO',
            'department': 'Finance',
            'status': 'Active'
        },
        {
            'full_name': 'Emily Rodriguez',
            'email': 'coo@company.com',
            'password': 'coo123',
            'role': 'COO',
            'department': 'Operations',
            'status': 'Active'
        },
        {
            'full_name': 'David Thompson',
            'email': 'analyst1@company.com',
            'password': 'analyst123',
            'role': 'Business Analyst',
            'department': 'Strategy',
            'status': 'Active'
        },
        {
            'full_name': 'Jennifer Lee',
            'email': 'consultant@company.com',
            'password': 'consultant123',
            'role': 'Consultant',
            'department': 'Consulting',
            'status': 'Active'
        },
        {
            'full_name': 'Robert Wilson',
            'email': 'hr@company.com',
            'password': 'hr123',
            'role': 'HR Manager',
            'department': 'Human Resources',
            'status': 'Active'
        },
        {
            'full_name': 'Lisa Brown',
            'email': 'manager@company.com',
            'password': 'manager123',
            'role': 'Department Manager',
            'department': 'Sales',
            'status': 'Active'
        }
    ]
    
    for user_data in users_data:
        if not User.query.filter_by(email=user_data['email']).first():
            user = User(
                full_name=user_data['full_name'],
                email=user_data['email'],
                role=user_data['role'],
                department=user_data['department'],
                status=user_data['status']
            )
            user.set_password(user_data['password'])
            db.session.add(user)
    
    db.session.commit()
    print(f"✓ Created {len(users_data)} users")


def seed_strategic_goals():
    """Create sample strategic goals"""
    goals_data = [
        {
            'goal_name': 'Increase Revenue Growth by 15%',
            'description': 'Achieve 15% year-over-year revenue growth through market expansion and product innovation',
            'owner': 'Sarah Mitchell',
            'target_value': 15000000,
            'actual_value': 12500000,
            'progress_percentage': 83,
            'start_date': date(2024, 1, 1),
            'end_date': date(2024, 12, 31),
            'status': 'In Progress'
        },
        {
            'goal_name': 'Reduce Operating Costs by 10%',
            'description': 'Implement cost optimization initiatives across all departments',
            'owner': 'Michael Chen',
            'target_value': 5000000,
            'actual_value': 3500000,
            'progress_percentage': 70,
            'start_date': date(2024, 1, 1),
            'end_date': date(2024, 12, 31),
            'status': 'In Progress'
        },
        {
            'goal_name': 'Improve Customer Satisfaction to 90%',
            'description': 'Enhance customer experience through service improvements and technology upgrades',
            'owner': 'Emily Rodriguez',
            'target_value': 90,
            'actual_value': 85,
            'progress_percentage': 94,
            'start_date': date(2024, 1, 1),
            'end_date': date(2024, 12, 31),
            'status': 'In Progress'
        },
        {
            'goal_name': 'Launch Digital Transformation Initiative',
            'description': 'Complete digital transformation across all business units',
            'owner': 'John Anderson',
            'target_value': 100,
            'actual_value': 65,
            'progress_percentage': 65,
            'start_date': date(2024, 1, 1),
            'end_date': date(2024, 12, 31),
            'status': 'In Progress'
        },
        {
            'goal_name': 'Expand Market Share in Asia Pacific',
            'description': 'Increase market presence in APAC region through strategic partnerships',
            'owner': 'Lisa Brown',
            'target_value': 25,
            'actual_value': 18,
            'progress_percentage': 72,
            'start_date': date(2024, 1, 1),
            'end_date': date(2024, 12, 31),
            'status': 'In Progress'
        },
        {
            'goal_name': 'Achieve Carbon Neutrality',
            'description': 'Implement sustainability initiatives to achieve carbon neutral operations',
            'owner': 'Emily Rodriguez',
            'target_value': 100,
            'actual_value': 45,
            'progress_percentage': 45,
            'start_date': date(2024, 1, 1),
            'end_date': date(2025, 12, 31),
            'status': 'In Progress'
        },
        {
            'goal_name': 'Increase Employee Engagement Score',
            'description': 'Improve employee satisfaction and engagement through culture initiatives',
            'owner': 'Robert Wilson',
            'target_value': 85,
            'actual_value': 78,
            'progress_percentage': 92,
            'start_date': date(2024, 1, 1),
            'end_date': date(2024, 12, 31),
            'status': 'In Progress'
        },
        {
            'goal_name': 'Develop New Product Line',
            'description': 'Launch 3 new innovative products in the market',
            'owner': 'David Thompson',
            'target_value': 3,
            'actual_value': 2,
            'progress_percentage': 67,
            'start_date': date(2024, 1, 1),
            'end_date': date(2024, 12, 31),
            'status': 'In Progress'
        },
        {
            'goal_name': 'Improve Supply Chain Efficiency',
            'description': 'Optimize supply chain operations to reduce lead times',
            'owner': 'Emily Rodriguez',
            'target_value': 30,
            'actual_value': 25,
            'progress_percentage': 83,
            'start_date': date(2024, 1, 1),
            'end_date': date(2024, 12, 31),
            'status': 'In Progress'
        },
        {
            'goal_name': 'Strengthen Cybersecurity Posture',
            'description': 'Enhance cybersecurity measures and achieve compliance certifications',
            'owner': 'John Anderson',
            'target_value': 100,
            'actual_value': 88,
            'progress_percentage': 88,
            'start_date': date(2024, 1, 1),
            'end_date': date(2024, 12, 31),
            'status': 'In Progress'
        }
    ]
    
    for goal_data in goals_data:
        if not StrategicGoal.query.filter_by(goal_name=goal_data['goal_name']).first():
            goal = StrategicGoal(**goal_data)
            db.session.add(goal)
    
    db.session.commit()
    print(f"✓ Created {len(goals_data)} strategic goals")


def seed_transformation_initiatives():
    """Create sample transformation initiatives"""
    initiatives_data = [
        {
            'initiative_name': 'Cloud Migration Project',
            'description': 'Migrate all on-premise systems to cloud infrastructure',
            'owner': 'John Anderson',
            'budget': 2500000,
            'actual_cost': 1800000,
            'benefit_target': 5000000,
            'benefit_achieved': 2500000,
            'status': 'In Progress',
            'risk_level': 'Medium',
            'progress_percentage': 72,
            'start_date': date(2024, 1, 1),
            'end_date': date(2024, 12, 31)
        },
        {
            'initiative_name': 'ERP System Upgrade',
            'description': 'Upgrade legacy ERP system to modern platform',
            'owner': 'Emily Rodriguez',
            'budget': 3500000,
            'actual_cost': 2800000,
            'benefit_target': 7000000,
            'benefit_achieved': 3500000,
            'status': 'In Progress',
            'risk_level': 'High',
            'progress_percentage': 80,
            'start_date': date(2024, 1, 1),
            'end_date': date(2024, 12, 31)
        },
        {
            'initiative_name': 'AI-Powered Analytics Platform',
            'description': 'Implement AI and machine learning for business intelligence',
            'owner': 'David Thompson',
            'budget': 1800000,
            'actual_cost': 1200000,
            'benefit_target': 4000000,
            'benefit_achieved': 1800000,
            'status': 'In Progress',
            'risk_level': 'Medium',
            'progress_percentage': 67,
            'start_date': date(2024, 1, 1),
            'end_date': date(2024, 12, 31)
        },
        {
            'initiative_name': 'Customer Experience Transformation',
            'description': 'Redesign customer journey across all touchpoints',
            'owner': 'Lisa Brown',
            'budget': 1200000,
            'actual_cost': 900000,
            'benefit_target': 3000000,
            'benefit_achieved': 1500000,
            'status': 'In Progress',
            'risk_level': 'Low',
            'progress_percentage': 75,
            'start_date': date(2024, 1, 1),
            'end_date': date(2024, 12, 31)
        },
        {
            'initiative_name': 'Process Automation Initiative',
            'description': 'Automate manual processes using RPA and workflow tools',
            'owner': 'Emily Rodriguez',
            'budget': 800000,
            'actual_cost': 600000,
            'benefit_target': 2000000,
            'benefit_achieved': 1200000,
            'status': 'In Progress',
            'risk_level': 'Low',
            'progress_percentage': 75,
            'start_date': date(2024, 1, 1),
            'end_date': date(2024, 12, 31)
        },
        {
            'initiative_name': 'Digital Marketing Transformation',
            'description': 'Modernize marketing stack and implement digital-first strategy',
            'owner': 'Lisa Brown',
            'budget': 600000,
            'actual_cost': 450000,
            'benefit_target': 1500000,
            'benefit_achieved': 900000,
            'status': 'In Progress',
            'risk_level': 'Low',
            'progress_percentage': 75,
            'start_date': date(2024, 1, 1),
            'end_date': date(2024, 12, 31)
        },
        {
            'initiative_name': 'Data Governance Framework',
            'description': 'Establish comprehensive data governance and quality standards',
            'owner': 'David Thompson',
            'budget': 500000,
            'actual_cost': 350000,
            'benefit_target': 1000000,
            'benefit_achieved': 500000,
            'status': 'In Progress',
            'risk_level': 'Medium',
            'progress_percentage': 70,
            'start_date': date(2024, 1, 1),
            'end_date': date(2024, 12, 31)
        },
        {
            'initiative_name': 'Agile Transformation',
            'description': 'Transition development teams to agile methodology',
            'owner': 'John Anderson',
            'budget': 400000,
            'actual_cost': 300000,
            'benefit_target': 800000,
            'benefit_achieved': 400000,
            'status': 'In Progress',
            'risk_level': 'Medium',
            'progress_percentage': 75,
            'start_date': date(2024, 1, 1),
            'end_date': date(2024, 12, 31)
        }
    ]
    
    for initiative_data in initiatives_data:
        if not TransformationInitiative.query.filter_by(initiative_name=initiative_data['initiative_name']).first():
            initiative = TransformationInitiative(**initiative_data)
            db.session.add(initiative)
    
    db.session.commit()
    print(f"✓ Created {len(initiatives_data)} transformation initiatives")


def seed_kpis():
    """Create sample KPIs"""
    kpis_data = [
        {'kpi_name': 'Revenue Growth Rate', 'department': 'Finance', 'target': 15, 'actual': 12, 'performance_score': 80, 'status': 'Good'},
        {'kpi_name': 'Profit Margin', 'department': 'Finance', 'target': 25, 'actual': 22, 'performance_score': 88, 'status': 'Good'},
        {'kpi_name': 'Customer Satisfaction Score', 'department': 'Sales', 'target': 90, 'actual': 85, 'performance_score': 94, 'status': 'Good'},
        {'kpi_name': 'Employee Productivity Index', 'department': 'HR', 'target': 85, 'actual': 82, 'performance_score': 96, 'status': 'Excellent'},
        {'kpi_name': 'Operational Efficiency', 'department': 'Operations', 'target': 90, 'actual': 87, 'performance_score': 97, 'status': 'Excellent'},
        {'kpi_name': 'Customer Retention Rate', 'department': 'Sales', 'target': 95, 'actual': 92, 'performance_score': 97, 'status': 'Excellent'},
        {'kpi_name': 'Cost Reduction Achievement', 'department': 'Finance', 'target': 10, 'actual': 7, 'performance_score': 70, 'status': 'Average'},
        {'kpi_name': 'On-Time Delivery Rate', 'department': 'Operations', 'target': 98, 'actual': 95, 'performance_score': 97, 'status': 'Excellent'},
        {'kpi_name': 'Employee Engagement Score', 'department': 'HR', 'target': 85, 'actual': 78, 'performance_score': 92, 'status': 'Good'},
        {'kpi_name': 'Market Share Growth', 'department': 'Marketing', 'target': 5, 'actual': 3, 'performance_score': 60, 'status': 'Average'},
        {'kpi_name': 'Inventory Turnover Ratio', 'department': 'Operations', 'target': 8, 'actual': 7, 'performance_score': 88, 'status': 'Good'},
        {'kpi_name': 'Sales Conversion Rate', 'department': 'Sales', 'target': 25, 'actual': 22, 'performance_score': 88, 'status': 'Good'},
        {'kpi_name': 'Customer Acquisition Cost', 'department': 'Marketing', 'target': 500, 'actual': 550, 'performance_score': 91, 'status': 'Good'},
        {'kpi_name': 'Employee Attrition Rate', 'department': 'HR', 'target': 10, 'actual': 12, 'performance_score': 83, 'status': 'Good'},
        {'kpi_name': 'Return on Investment (ROI)', 'department': 'Finance', 'target': 20, 'actual': 18, 'performance_score': 90, 'status': 'Excellent'},
        {'kpi_name': 'Net Promoter Score', 'department': 'Sales', 'target': 50, 'actual': 45, 'performance_score': 90, 'status': 'Excellent'},
        {'kpi_name': 'Average Handle Time', 'department': 'Operations', 'target': 300, 'actual': 320, 'performance_score': 94, 'status': 'Good'},
        {'kpi_name': 'First Call Resolution', 'department': 'Operations', 'target': 85, 'actual': 82, 'performance_score': 96, 'status': 'Excellent'},
        {'kpi_name': 'Training Completion Rate', 'department': 'HR', 'target': 95, 'actual': 90, 'performance_score': 95, 'status': 'Excellent'},
        {'kpi_name': 'Budget Variance', 'department': 'Finance', 'target': 5, 'actual': 7, 'performance_score': 71, 'status': 'Average'}
    ]
    
    for kpi_data in kpis_data:
        if not KPI.query.filter_by(kpi_name=kpi_data['kpi_name'], department=kpi_data['department']).first():
            kpi = KPI(**kpi_data)
            db.session.add(kpi)
    
    db.session.commit()
    print(f"✓ Created {len(kpis_data)} KPIs")


def seed_revenue():
    """Create sample revenue data"""
    regions = ['North America', 'Europe', 'Asia Pacific', 'Latin America', 'Middle East']
    years = [2023, 2024]
    
    for year in years:
        for month in range(1, 13):
            for region in regions:
                base_amount = random.uniform(800000, 1500000)
                if year == 2024:
                    base_amount *= 1.12  # 12% growth
                
                revenue = Revenue(
                    region=region,
                    month=month,
                    year=year,
                    amount=round(base_amount, 2)
                )
                db.session.add(revenue)
    
    db.session.commit()
    print(f"✓ Created {len(regions) * 12 * 2} revenue records")


def seed_expenses():
    """Create sample expense data"""
    categories = ['Salaries', 'Marketing', 'Operations', 'IT Infrastructure', 'R&D', 'Legal', 'Administration']
    years = [2023, 2024]
    
    for year in years:
        for month in range(1, 13):
            for category in categories:
                base_amount = random.uniform(200000, 800000)
                if year == 2024:
                    base_amount *= 1.05  # 5% increase
                
                expense = Expense(
                    category=category,
                    month=month,
                    year=year,
                    amount=round(base_amount, 2)
                )
                db.session.add(expense)
    
    db.session.commit()
    print(f"✓ Created {len(categories) * 12 * 2} expense records")


def seed_employees():
    """Create sample employee data"""
    departments = ['Sales', 'Marketing', 'Finance', 'Operations', 'IT', 'HR', 'R&D', 'Legal']
    designations = ['Manager', 'Senior Analyst', 'Analyst', 'Director', 'Specialist', 'Lead', 'Associate']
    
    first_names = ['James', 'Mary', 'Robert', 'Patricia', 'John', 'Jennifer', 'Michael', 'Linda', 'David', 'Elizabeth',
                   'William', 'Barbara', 'Richard', 'Susan', 'Joseph', 'Jessica', 'Thomas', 'Sarah', 'Charles', 'Karen']
    last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez',
                  'Hernandez', 'Lopez', 'Gonzalez', 'Wilson', 'Anderson', 'Thomas', 'Taylor', 'Moore', 'Jackson', 'Martin']
    
    for i in range(50):
        employee = Employee(
            employee_name=f"{random.choice(first_names)} {random.choice(last_names)}",
            department=random.choice(departments),
            designation=random.choice(designations),
            salary=random.uniform(50000, 150000),
            productivity_score=random.uniform(70, 95),
            training_hours=random.uniform(20, 80),
            hire_date=date(random.randint(2018, 2023), random.randint(1, 12), random.randint(1, 28)),
            status='Active'
        )
        db.session.add(employee)
    
    db.session.commit()
    print(f"✓ Created 50 employees")


def seed_customers():
    """Create sample customer data"""
    segments = ['Enterprise', 'Mid-Market', 'Small Business', 'Government']
    regions = ['North America', 'Europe', 'Asia Pacific', 'Latin America']
    
    company_names = ['TechCorp', 'Global Solutions', 'Innovate Inc', 'Prime Systems', 'Apex Technologies',
                     'Nexus Group', 'Vertex Corp', 'Strategic Partners', 'Elite Services', 'Pioneer Industries',
                     'Summit Holdings', 'Catalyst Solutions', 'Dynamics Corp', 'Visionary Tech', 'Pinnacle Group',
                     'Meridian Systems', 'Quantum Solutions', 'Stellar Corp', 'Horizon Technologies', 'Apex Dynamics']
    
    for i in range(100):
        customer = Customer(
            customer_name=f"{random.choice(company_names)} {i+1}",
            segment=random.choice(segments),
            region=random.choice(regions),
            revenue_contribution=random.uniform(10000, 500000),
            satisfaction_score=random.uniform(70, 95),
            acquisition_date=date(random.randint(2020, 2023), random.randint(1, 12), random.randint(1, 28)),
            status='Active'
        )
        db.session.add(customer)
    
    db.session.commit()
    print(f"✓ Created 100 customers")


def seed_risks():
    """Create sample risk data"""
    risks_data = [
        {'risk_name': 'Cybersecurity Breach', 'category': 'Technology', 'impact': 'High', 'probability': 'Medium', 'risk_score': 75, 'mitigation_plan': 'Implement advanced security measures and regular audits', 'status': 'Open'},
        {'risk_name': 'Supply Chain Disruption', 'category': 'Operations', 'impact': 'High', 'probability': 'Medium', 'risk_score': 75, 'mitigation_plan': 'Diversify suppliers and maintain inventory buffers', 'status': 'Open'},
        {'risk_name': 'Regulatory Compliance Changes', 'category': 'Legal', 'impact': 'High', 'probability': 'Low', 'risk_score': 50, 'mitigation_plan': 'Establish compliance monitoring system', 'status': 'Open'},
        {'risk_name': 'Key Talent Attrition', 'category': 'HR', 'impact': 'Medium', 'probability': 'Medium', 'risk_score': 50, 'mitigation_plan': 'Implement retention programs and succession planning', 'status': 'Open'},
        {'risk_name': 'Market Volatility', 'category': 'Financial', 'impact': 'High', 'probability': 'Medium', 'risk_score': 75, 'mitigation_plan': 'Diversify portfolio and hedge strategies', 'status': 'Open'},
        {'risk_name': 'Technology Obsolescence', 'category': 'Technology', 'impact': 'Medium', 'probability': 'Medium', 'risk_score': 50, 'mitigation_plan': 'Continuous technology assessment and upgrade planning', 'status': 'Open'},
        {'risk_name': 'Competitive Pressure', 'category': 'Strategy', 'impact': 'High', 'probability': 'High', 'risk_score': 90, 'mitigation_plan': 'Innovation initiatives and market differentiation', 'status': 'Open'},
        {'risk_name': 'Currency Fluctuation', 'category': 'Financial', 'impact': 'Medium', 'probability': 'Medium', 'risk_score': 50, 'mitigation_plan': 'Currency hedging and local currency pricing', 'status': 'Open'},
        {'risk_name': 'Data Quality Issues', 'category': 'Technology', 'impact': 'Medium', 'probability': 'Low', 'risk_score': 25, 'mitigation_plan': 'Implement data governance framework', 'status': 'Open'},
        {'risk_name': 'Project Delivery Delays', 'category': 'Operations', 'impact': 'Medium', 'probability': 'Medium', 'risk_score': 50, 'mitigation_plan': 'Improved project management and resource allocation', 'status': 'Open'},
        {'risk_name': 'Customer Churn', 'category': 'Sales', 'impact': 'High', 'probability': 'Medium', 'risk_score': 75, 'mitigation_plan': 'Customer success programs and loyalty initiatives', 'status': 'Open'},
        {'risk_name': 'Intellectual Property Theft', 'category': 'Legal', 'impact': 'High', 'probability': 'Low', 'risk_score': 50, 'mitigation_plan': 'Enhanced IP protection and legal safeguards', 'status': 'Open'},
        {'risk_name': 'Natural Disasters', 'category': 'Operations', 'impact': 'High', 'probability': 'Low', 'risk_score': 50, 'mitigation_plan': 'Business continuity planning and disaster recovery', 'status': 'Open'},
        {'risk_name': 'Reputation Damage', 'category': 'Strategy', 'impact': 'High', 'probability': 'Low', 'risk_score': 50, 'mitigation_plan': 'Crisis management and proactive communication', 'status': 'Open'},
        {'risk_name': 'Vendor Dependency', 'category': 'Operations', 'impact': 'Medium', 'probability': 'Medium', 'risk_score': 50, 'mitigation_plan': 'Multi-vendor strategy and vendor assessment', 'status': 'Open'},
        {'risk_name': 'Budget Overruns', 'category': 'Finance', 'impact': 'Medium', 'probability': 'Medium', 'risk_score': 50, 'mitigation_plan': 'Strict budget controls and regular reviews', 'status': 'Open'},
        {'risk_name': 'Skill Gaps', 'category': 'HR', 'impact': 'Medium', 'probability': 'Medium', 'risk_score': 50, 'mitigation_plan': 'Training programs and talent acquisition', 'status': 'Open'},
        {'risk_name': 'Integration Failures', 'category': 'Technology', 'impact': 'Medium', 'probability': 'Medium', 'risk_score': 50, 'mitigation_plan': 'Thorough testing and phased implementation', 'status': 'Open'},
        {'risk_name': 'Change Resistance', 'category': 'HR', 'impact': 'Medium', 'probability': 'Medium', 'risk_score': 50, 'mitigation_plan': 'Change management and communication strategy', 'status': 'Open'},
        {'risk_name': 'Economic Downturn', 'category': 'Financial', 'impact': 'High', 'probability': 'Medium', 'risk_score': 75, 'mitigation_plan': 'Cost flexibility and diversified revenue streams', 'status': 'Open'}
    ]
    
    for risk_data in risks_data:
        if not Risk.query.filter_by(risk_name=risk_data['risk_name']).first():
            risk = Risk(**risk_data)
            db.session.add(risk)
    
    db.session.commit()
    print(f"✓ Created {len(risks_data)} risks")


def seed_swot():
    """Create sample SWOT analysis data"""
    swot_data = [
        {'swot_type': 'Strengths', 'description': 'Strong brand recognition and market position', 'category': 'Brand', 'priority': 'High'},
        {'swot_type': 'Strengths', 'description': 'Experienced leadership team', 'category': 'Leadership', 'priority': 'High'},
        {'swot_type': 'Strengths', 'description': 'Diverse product portfolio', 'category': 'Products', 'priority': 'High'},
        {'swot_type': 'Strengths', 'description': 'Strong financial position', 'category': 'Finance', 'priority': 'High'},
        {'swot_type': 'Strengths', 'description': 'Advanced technology infrastructure', 'category': 'Technology', 'priority': 'Medium'},
        {'swot_type': 'Weaknesses', 'description': 'Legacy systems in some departments', 'category': 'Technology', 'priority': 'High'},
        {'swot_type': 'Weaknesses', 'description': 'Limited presence in emerging markets', 'category': 'Market', 'priority': 'Medium'},
        {'swot_type': 'Weaknesses', 'description': 'High dependency on key suppliers', 'category': 'Operations', 'priority': 'Medium'},
        {'swot_type': 'Weaknesses', 'description': 'Slow decision-making process', 'category': 'Operations', 'priority': 'Medium'},
        {'swot_type': 'Weaknesses', 'description': 'Aging workforce in critical roles', 'category': 'HR', 'priority': 'Medium'},
        {'swot_type': 'Opportunities', 'description': 'Expansion into Asian markets', 'category': 'Market', 'priority': 'High'},
        {'swot_type': 'Opportunities', 'description': 'Digital transformation trends', 'category': 'Technology', 'priority': 'High'},
        {'swot_type': 'Opportunities', 'description': 'Strategic partnerships and acquisitions', 'category': 'Strategy', 'priority': 'High'},
        {'swot_type': 'Opportunities', 'description': 'Growing demand for sustainable solutions', 'category': 'Market', 'priority': 'Medium'},
        {'swot_type': 'Opportunities', 'description': 'AI and automation adoption', 'category': 'Technology', 'priority': 'High'},
        {'swot_type': 'Threats', 'description': 'Intense competition from new entrants', 'category': 'Competition', 'priority': 'High'},
        {'swot_type': 'Threats', 'description': 'Economic uncertainty', 'category': 'Economic', 'priority': 'High'},
        {'swot_type': 'Threats', 'description': 'Regulatory changes', 'category': 'Legal', 'priority': 'Medium'},
        {'swot_type': 'Threats', 'description': 'Rapid technology changes', 'category': 'Technology', 'priority': 'Medium'},
        {'swot_type': 'Threats', 'description': 'Talent shortage in key areas', 'category': 'HR', 'priority': 'Medium'}
    ]
    
    for swot_item in swot_data:
        swot = SWOT(**swot_item)
        db.session.add(swot)
    
    db.session.commit()
    print(f"✓ Created {len(swot_data)} SWOT items")


def seed_gap_analysis():
    """Create sample gap analysis data"""
    gap_data = [
        {'area': 'Digital Maturity', 'current_state': 'Partial digital adoption with legacy systems', 'future_state': 'Fully digital organization with modern stack', 'gap_percentage': 60, 'recommendation': 'Accelerate cloud migration and digital transformation initiatives', 'priority': 'High', 'status': 'Open'},
        {'area': 'Customer Experience', 'current_state': 'Fragmented customer journey across channels', 'future_state': 'Seamless omnichannel customer experience', 'gap_percentage': 45, 'recommendation': 'Implement integrated CRM and customer journey mapping', 'priority': 'High', 'status': 'Open'},
        {'area': 'Data Analytics', 'current_state': 'Basic reporting with limited insights', 'future_state': 'Advanced analytics with AI-powered predictions', 'gap_percentage': 70, 'recommendation': 'Invest in analytics platform and data science team', 'priority': 'High', 'status': 'Open'},
        {'area': 'Process Efficiency', 'current_state': 'Manual processes with significant bottlenecks', 'future_state': 'Automated workflows with high efficiency', 'gap_percentage': 55, 'recommendation': 'Implement process automation and workflow optimization', 'priority': 'Medium', 'status': 'Open'},
        {'area': 'Talent Capabilities', 'current_state': 'Skill gaps in emerging technologies', 'future_state': 'Workforce equipped with future-ready skills', 'gap_percentage': 50, 'recommendation': 'Launch comprehensive upskilling and reskilling programs', 'priority': 'Medium', 'status': 'Open'},
        {'area': 'Innovation Culture', 'current_state': 'Conservative approach to innovation', 'future_state': 'Agile innovation culture with rapid experimentation', 'gap_percentage': 65, 'recommendation': 'Establish innovation labs and encourage experimentation', 'priority': 'Medium', 'status': 'Open'},
        {'area': 'Supply Chain Resilience', 'current_state': 'Single-source dependencies and limited visibility', 'future_state': 'Diversified supply chain with real-time visibility', 'gap_percentage': 50, 'recommendation': 'Diversify supplier base and implement supply chain analytics', 'priority': 'Medium', 'status': 'Open'},
        {'area': 'Sustainability', 'current_state': 'Basic sustainability initiatives', 'future_state': 'Industry-leading sustainability practices', 'gap_percentage': 70, 'recommendation': 'Develop comprehensive ESG strategy and carbon reduction plan', 'priority': 'High', 'status': 'Open'}
    ]
    
    for gap_item in gap_data:
        if not GapAnalysis.query.filter_by(area=gap_item['area']).first():
            gap = GapAnalysis(**gap_item)
            db.session.add(gap)
    
    db.session.commit()
    print(f"✓ Created {len(gap_data)} gap analysis items")


def seed_notifications():
    """Create sample notifications"""
    notifications_data = [
        {'title': 'Goal Delay Alert', 'message': 'Strategic goal "Increase Revenue Growth by 15%" is at risk of delay', 'status': 'Unread', 'priority': 'High'},
        {'title': 'Budget Exceeded', 'message': 'ERP System Upgrade initiative has exceeded budget by 15%', 'status': 'Unread', 'priority': 'High'},
        {'title': 'KPI Below Target', 'message': 'Market Share Growth KPI is performing below target', 'status': 'Unread', 'priority': 'Medium'},
        {'title': 'Risk Alert', 'message': 'Competitive Pressure risk has escalated to Critical level', 'status': 'Unread', 'priority': 'High'},
        {'title': 'Productivity Alert', 'message': 'Employee productivity in Operations department has declined', 'status': 'Unread', 'priority': 'Medium'},
        {'title': 'New Recommendation', 'message': 'AI engine has generated new revenue growth recommendations', 'status': 'Unread', 'priority': 'Medium'},
        {'title': 'Report Ready', 'message': 'Monthly Executive Report is ready for review', 'status': 'Unread', 'priority': 'Low'},
        {'title': 'Initiative Milestone', 'message': 'Cloud Migration Project has reached 75% completion', 'status': 'Unread', 'priority': 'Medium'}
    ]
    
    for notification_data in notifications_data:
        notification = Notification(**notification_data)
        db.session.add(notification)
    
    db.session.commit()
    print(f"✓ Created {len(notifications_data)} notifications")


def seed_operational_metrics():
    """Create sample operational metrics"""
    processes = ['Order Processing', 'Inventory Management', 'Quality Control', 'Logistics', 'Customer Support', 'Manufacturing', 'Procurement', 'Product Development']
    
    for process in processes:
        metric = OperationalMetric(
            process_name=process,
            process_cost=random.uniform(50000, 200000),
            cycle_time=random.uniform(2, 10),
            efficiency_score=random.uniform(75, 92),
            department=random.choice(['Operations', 'Manufacturing', 'Logistics', 'Quality']),
            status='Active'
        )
        db.session.add(metric)
    
    db.session.commit()
    print(f"✓ Created {len(processes)} operational metrics")


def seed_recommendations():
    """Create sample AI recommendations"""
    recommendations_data = [
        {'category': 'Revenue Growth', 'title': 'Expand into Asian Markets', 'description': 'Based on market analysis, expanding into Asian markets could increase revenue by 20-25%', 'confidence_score': 85, 'priority': 'High', 'status': 'Pending'},
        {'category': 'Cost Optimization', 'title': 'Implement Cloud Cost Management', 'description': 'Optimizing cloud infrastructure could reduce IT costs by 15-20%', 'confidence_score': 78, 'priority': 'Medium', 'status': 'Pending'},
        {'category': 'Customer Retention', 'title': 'Launch Customer Loyalty Program', 'description': 'Implementing a loyalty program could improve retention by 10-15%', 'confidence_score': 82, 'priority': 'High', 'status': 'Pending'},
        {'category': 'Operational Improvement', 'title': 'Automate Manual Processes', 'description': 'RPA implementation could reduce process time by 40%', 'confidence_score': 90, 'priority': 'High', 'status': 'Pending'},
        {'category': 'Strategic Priority', 'title': 'Focus on Digital Transformation', 'description': 'Accelerating digital transformation should be top strategic priority', 'confidence_score': 88, 'priority': 'High', 'status': 'Pending'},
        {'category': 'Risk Mitigation', 'title': 'Enhance Cybersecurity Measures', 'description': 'Implement zero-trust architecture to reduce cybersecurity risks', 'confidence_score': 85, 'priority': 'High', 'status': 'Pending'},
        {'category': 'Revenue Growth', 'title': 'Develop New Product Lines', 'description': 'Launching 2-3 new products could drive 15% revenue growth', 'confidence_score': 75, 'priority': 'Medium', 'status': 'Pending'},
        {'category': 'Cost Optimization', 'title': 'Optimize Supply Chain', 'description': 'Supply chain optimization could reduce costs by 8-12%', 'confidence_score': 80, 'priority': 'Medium', 'status': 'Pending'},
        {'category': 'Customer Retention', 'title': 'Improve Customer Support', 'description': 'Enhancing support quality could increase satisfaction by 12%', 'confidence_score': 77, 'priority': 'Medium', 'status': 'Pending'},
        {'category': 'Operational Improvement', 'title': 'Implement Lean Methodology', 'description': 'Lean implementation could improve efficiency by 20%', 'confidence_score': 85, 'priority': 'Medium', 'status': 'Pending'}
    ]
    
    for rec_data in recommendations_data:
        recommendation = Recommendation(**rec_data)
        db.session.add(recommendation)
    
    db.session.commit()
    print(f"✓ Created {len(recommendations_data)} recommendations")


def seed_all_data():
    """Seed all sample data"""
    with app.app_context():
        print("\n=== Seeding Database with Sample Data ===\n")
        
        # Clear existing data
        db.drop_all()
        db.create_all()
        print("✓ Database tables created")
        
        # Seed all data
        seed_users()
        seed_strategic_goals()
        seed_transformation_initiatives()
        seed_kpis()
        seed_revenue()
        seed_expenses()
        seed_employees()
        seed_customers()
        seed_risks()
        seed_swot()
        seed_gap_analysis()
        seed_notifications()
        seed_operational_metrics()
        seed_recommendations()
        
        print("\n=== Database Seeding Complete ===")
        print("\nDefault Login Credentials:")
        print("Email: admin@company.com")
        print("Password: admin123")
        print("\nOther test accounts:")
        print("CEO: ceo@company.com / ceo123")
        print("CFO: cfo@company.com / cfo123")
        print("COO: coo@company.com / coo123")


if __name__ == '__main__':
    seed_all_data()
