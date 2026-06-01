# Changelog

All notable changes to LifeLine AI will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-05-31

### Added

- **Emergency Intake Agent**: Entry point for collecting emergency information (location, emergency type, optional destination) with input validation and emergency request ID generation.
- **Hospital Intelligence Agent**: Identifies and ranks nearby hospitals based on distance, available beds, emergency services, and specialization.
- **Ambulance Discovery Agent**: Locates nearest available ambulances and calculates estimated arrival times.
- **Route Intelligence Agent**: Generates emergency-optimized routes considering distance, travel time, congestion, flood risk, and road closures.
- **Risk Assessment Agent**: Evaluates route and operational risks, classifying them as Low, Medium, or High with recommendations.
- **Decision Support Agent**: Combines outputs from all agents to generate the best action plan (recommended hospital, ambulance, and route).
- **Emergency Dashboard Agent**: Visual dashboard displaying active emergencies, hospital availability, ambulance locations, route analytics, and risk zones.
- **Web Application**: Flask-based web app with index and result pages for user interaction.
- **Static QR Code Generation**: QR-based emergency request capability.
- **PDF Report Generation**: Post-emergency report generation in PDF format.
- **Analytics Dashboard**: Historical data visualization and emergency analytics.
- **CI/CD Pipeline**: GitLab CI configuration for automated testing and deployment.

### Security

- Input validation for all user-submitted data.
- Location data protection measures.
- Secure communication protocols between agents.

[1.0.0]: https://code.swecha.org/Manasvi1/lifelineai-hackathon/-/tags/v1.0.0