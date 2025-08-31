from flask import render_template, request, flash, redirect, url_for
from app import app
import logging

@app.route('/')
def home():
    """Home page with welcome message and social media links"""
    return render_template('home.html')

@app.route('/projects')
def projects():
    """Projects page showcasing GitHub repositories"""
    # Project data based on the requirements
    projects = [
        {
            'title': 'SQL Project – LHL',
            'description': 'Comprehensive SQL analysis project demonstrating advanced database querying and data manipulation techniques.',
            'github_url': 'https://github.com/gu12934/SQL-Project-LHL',
            'technologies': ['SQL', 'Database Analysis', 'Data Manipulation']
        },
        {
            'title': 'Final Capstone Project – LHL',
            'description': 'Capstone project showcasing end-to-end data science methodology and machine learning implementation.',
            'github_url': 'https://github.com/gu12934/LHL_Final_Capstone_Project',
            'technologies': ['Python', 'Machine Learning', 'Data Science']
        },
        {
            'title': 'Tableau Dashboard Project',
            'description': 'Interactive data visualization project using Tableau for business intelligence and analytics.',
            'github_url': 'https://github.com/gu12934/LHL-Final-Project-Tableau',
            'technologies': ['Tableau', 'Data Visualization', 'Business Intelligence']
        },
        {
            'title': 'Statistical Modelling Project',
            'description': 'Advanced statistical modeling project applying various statistical techniques for data analysis.',
            'github_url': 'https://github.com/gu12934/-LHL-Statistical-Modelling-Project',
            'technologies': ['Statistics', 'Python', 'Data Modeling']
        }
    ]
    return render_template('projects.html', projects=projects)

@app.route('/experience')
def experience():
    """Experience page with professional timeline"""
    # Education data
    education = [
        {
            'degree': 'Master of Science in Data Science',
            'institution': 'Currently pursuing',
            'period': 'Present',
            'status': 'current'
        },
        {
            'degree': 'Bachelor of Science in Biological Sciences',
            'institution': 'University of Calgary',
            'period': 'September 2015 - June 2020',
            'status': 'completed'
        }
    ]
    
    # Bootcamps data
    bootcamps = [
        {
            'program': 'Lighthouse Labs - Data Analytics Flex (Careers in Energy)',
            'period': 'Sept 2023 - Feb 2024'
        },
        {
            'program': 'SAIT Data Analytics (Tech Talent Careers)',
            'period': 'April 2022 - Aug 2022'
        },
        {
            'program': 'Alberta Machine Intelligence Institute (Amii)',
            'period': 'Dec 2021 - March 2022'
        },
        {
            'program': 'Npower Calgary (Junior Data Analyst)',
            'period': 'May 2021 - August 2021'
        }
    ]
    
    # Work experience data
    experience_timeline = [
        {
            'title': 'Business Analyst',
            'company': 'Halo Health',
            'period': 'Current',
            'description': 'Working as a Business Analyst focusing on data analysis and healthcare insights.',
            'status': 'current'
        },
        {
            'title': 'Data Science Intern',
            'company': 'Nutrien Inc',
            'period': 'Jan 2025 – April 2025',
            'description': 'Data science internship focusing on agricultural data analysis and machine learning applications.'
        },
        {
            'title': 'Data Science Intern',
            'company': 'FYMAB Inc.',
            'period': 'April 2024 – June 2024',
            'description': 'Data science internship developing analytical solutions and machine learning models.'
        },
        {
            'title': 'Technical Instructor',
            'company': 'Makerkids Leaside',
            'period': 'Sept 2021 – Present',
            'description': 'Teaching programming including Robotics, Coding and Minecraft to young learners.'
        },
        {
            'title': 'Applied Data Science Lab (ADSL) Intern',
            'company': 'Cybera Inc, Calgary, AB',
            'period': 'April 2022 - August 2022',
            'description': 'Developing computer vision models to calculate distance among objects and conduct object detection.'
        },
        {
            'title': 'Scientific Analyst',
            'company': 'Motionhall Inc, Vancouver, BC',
            'period': 'December 2021 – March 2022',
            'description': 'Studying and reviewing the mechanisms of action and scientific specifics of new medical innovations being developed by biotech companies around the globe.'
        },
        {
            'title': 'Machine Learning Technician I',
            'company': 'Alberta Machine Intelligence Institute (AMII)',
            'period': 'December 2021 - March 2022',
            'description': 'Working on machine learning projects and research initiatives.'
        },
        {
            'title': 'System Consultant',
            'company': 'Longview Systems Inc, Calgary, AB',
            'period': 'August 2021 - December 2021',
            'description': 'Provide fully documented customer issues in a ticket management system, analyze customer symptoms, determine urgency, and provide resolution to customer issues.'
        },
        {
            'title': 'Research Fellow/Analyst',
            'company': 'HSBC Social Innovation Academy',
            'period': 'September 2020 - April 2021',
            'description': 'Worked on Bootcamps for Change (BCFC) Case Study and Connect First Credit Union (CFCU) Case Study.'
        }
    ]
    
    return render_template('experience.html', 
                         education=education, 
                         bootcamps=bootcamps, 
                         experience=experience_timeline)

@app.route('/about')
def about():
    """About Me page with personal journey and published articles"""
    # Published articles and features
    articles = [
        {
            'title': 'Lighthouse Labs Success Story',
            'url': 'https://www.lighthouselabs.ca/en/blog/success-story-gurmol-sohi',
            'description': 'Featured success story highlighting the journey through data analytics bootcamp.'
        },
        {
            'title': 'How the COVID Pandemic Inspired My Pivot into Tech',
            'url': 'https://medium.com/@gurmolsofly12/how-the-covid-pandemic-inspired-my-pivot-into-tech-8a3143354246',
            'description': 'STEM Fellowship COVID-19 Vaccine Hesitancy Research and career transition story.'
        },
        {
            'title': 'Venture for Canada (VFC) 2021',
            'url': 'https://medium.com/@gurmolsofly12/venture-for-canada-vfc-2021-56ea05252de',
            'description': 'Experience and insights from participating in Venture for Canada program.'
        },
        {
            'title': 'Career Switching into Technology',
            'url': 'https://www.linkedin.com/posts/careers-in-technology-and-innovation_are-you-considering-switching-careers-into-activity-7275162924426346497-Hct-/',
            'description': 'LinkedIn feature on career switching and technology innovation.'
        }
    ]
    
    # Community involvement
    community_activities = [
        'Board member of Sikh Youth Calgary',
        'Board member of Mazboot Youth Initiative',
        'Volunteer with various non-profits',
        'Hackathon participant (Cybera Electron cohort, NeuroNexus)',
        'Podcast guest on The Rejected Pre-Med Podcast',
        'Podcast guest on Leaders, Innovators and Big Ideas'
    ]
    
    return render_template('about.html', articles=articles, community_activities=community_activities)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    """Contact page with form functionality"""
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        
        # Log the contact form submission (in a real app, you'd send an email or save to database)
        logging.info(f"Contact form submission - Name: {name}, Email: {email}, Message: {message}")
        
        flash('Thank you for your message! I\'ll get back to you soon.', 'success')
        return redirect(url_for('contact'))
    
    return render_template('contact.html')

@app.errorhandler(404)
def not_found_error(error):
    """Handle 404 errors"""
    return render_template('base.html'), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return render_template('base.html'), 500
