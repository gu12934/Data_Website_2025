# Portfolio Website for Gurmol Sohi

## Overview

This is a personal portfolio website for Gurmol Sohi, a Canadian data analyst and researcher based in Calgary. The site showcases his professional journey from biological sciences to data analytics, featuring his projects, experience, and community involvement. Built as a Flask web application, it serves as a comprehensive digital presence highlighting his transition from pre-med to tech and his passion for data science and community building.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Template Engine**: Jinja2 templating system integrated with Flask
- **UI Framework**: Bootstrap 5 with dark theme for responsive design
- **CSS Architecture**: Custom CSS built on top of Bootstrap for enhanced styling
- **JavaScript**: Vanilla JavaScript for interactive features including scroll effects, form validation, and animations
- **Layout Pattern**: Template inheritance using a base template for consistent navigation and footer across all pages

### Backend Architecture
- **Web Framework**: Flask (Python) chosen for its simplicity and rapid development capabilities
- **Routing Strategy**: Centralized routing in routes.py to separate concerns from the main application file
- **Application Structure**: Modular design with separate files for app initialization, routing, and entry points
- **Session Management**: Flask sessions with configurable secret key for development and production environments
- **Logging**: Built-in Python logging configured for debugging and monitoring

### Page Structure
- **Home Page**: Hero section with introduction and social media links
- **Projects Page**: Showcase of GitHub repositories with descriptions and technology tags
- **Experience Page**: Professional timeline and educational background
- **About Page**: Personal story and values
- **Contact Page**: Contact form for visitor inquiries

### Static Assets Management
- **CSS**: Custom stylesheet extending Bootstrap for brand-specific styling
- **JavaScript**: Modular JavaScript for enhanced user interactions
- **Icons**: Font Awesome integration for consistent iconography
- **Responsive Design**: Mobile-first approach ensuring compatibility across devices

## External Dependencies

### Frontend Dependencies
- **Bootstrap 5**: CSS framework via CDN for responsive design and dark theme
- **Font Awesome 6**: Icon library via CDN for consistent iconography throughout the site

### Backend Dependencies
- **Flask**: Core web framework for Python
- **Python Standard Library**: Logging and OS modules for application configuration

### Development Tools
- **Debug Mode**: Enabled for development with hot reloading
- **Environment Variables**: Support for SESSION_SECRET configuration

### Social Media Integrations
- **LinkedIn**: Professional networking profile integration
- **GitHub**: Direct links to project repositories
- **Medium**: Blog articles and thought leadership content
- **YouTube**: Video content and channel promotion
- **Topmate**: Professional consultation platform
- **Tableau Public**: Data visualization portfolio

### Third-party Services
- **GitHub**: Repository hosting and project showcase
- **CDN Services**: External content delivery for Bootstrap and Font Awesome assets