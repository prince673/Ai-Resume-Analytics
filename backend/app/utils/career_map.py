# Skill to Role Mappings and Learning Paths

# Maps a set of skills (or keywords) to a Job Role
ROLE_SKILL_CLUSTERS = {
    "Data Scientist": ["python", "machine learning", "statistics", "sql", "pandas", "scikit-learn", "tensorflow", "pytorch", "deep learning", "nlp"],
    "Data Analyst": ["sql", "excel", "python", "tableau", "power bi", "statistics", "data visualization", "r", "sas"],
    "Backend Developer": ["python", "java", "django", "fastapi", "flask", "sql", "docker", "kubernetes", "rest api", "nodejs", "express", "go", "ruby", "c#", "php"],
    "Frontend Developer": ["javascript", "react", "html", "css", "typescript", "redux", "node.js", "angular", "vue", "tailwind", "figma"],
    "Full Stack Developer": ["javascript", "react", "python", "node.js", "sql", "docker", "aws", "typescript", "mongodb", "next.js"],
    "DevOps Engineer": ["docker", "kubernetes", "aws", "linux", "jenkins", "terraform", "ci/cd", "bash", "ansible", "azure", "gcp"],
    "Machine Learning Engineer": ["python", "tensorflow", "pytorch", "docker", "kubernetes", "algorithms", "aws", "mlops", "model serving"],
    # New Roles
    "Mobile Developer": ["swift", "kotlin", "ios", "android", "react native", "flutter", "objective-c", "dart", "mobile app development"],
    "QA Engineer": ["selenium", "testing", "automation", "junit", "pytest", "cypress", "quality assurance", "manual testing", "jira"],
    "Product Manager": ["product management", "agile", "scrum", "roadmap", "user stories", "market research", "jira", "leadership", "communication"],
    "UI/UX Designer": ["figma", "sketch", "adobe xd", "wireframing", "prototyping", "user research", "usability testing", "user interface", "user experience"],
    "Cybersecurity Analyst": ["network security", "penetration testing", "vulnerability assessment", "firewalls", "siem", "wireshark", "cryptography", "cissp", "linux"],
    "Cloud Architect": ["aws", "azure", "gcp", "cloud formation", "cloud architecture", "system design", "scalability", "ha", "disaster recovery"],
    "System Administrator": ["linux", "windows server", "active directory", "virtualization", "vmware", "bash", "powershell", "networking", "troubleshooting"],
    "Network Engineer": ["cisco", "networking", "tcp/ip", "switching", "routing", "vpn", "firewalls", "ccna", "ccnp"],
    "Business Analyst": ["requirements gathering", "process modeling", "sql", "excel", "visio", "scrum", "agile", "stakeholder management"],
    "Sales Representative": ["sales", "crm", "lead generation", "negotiation", "communication", "customer service", "salesforce", "cold calling"],
    "Digital Marketer": ["seo", "sem", "content marketing", "google analytics", "social media marketing", "email marketing", "copywriting", "advertising"],
}

# Learning Paths (Skills to learn + Project ideas)
LEARNING_PATHS = {
    "Data Scientist": {
        "skills_to_learn": ["Deep Learning", "NLP", "Big Data (Spark)", "Cloud AI Services"],
        "project_idea": "Build a predictive model for housing prices or a sentiment analysis tool.",
        "certification": "AWS Certified Machine Learning - Specialty"
    },
    "Data Analyst": {
        "skills_to_learn": ["Advanced SQL", "Python Scripting", "A/B Testing", "Business Intelligence"],
        "project_idea": "Create an interactive dashboard analyzing sales data.",
        "certification": "Google Data Analytics Professional Certificate"
    },
    "Backend Developer": {
        "skills_to_learn": ["System Design", "Microservices", "Cloud Architecture", "NoSQL"],
        "project_idea": "Design and build a scalable RESTful API with authentication.",
        "certification": "AWS Certified Developer - Associate"
    },
    "Frontend Developer": {
        "skills_to_learn": ["Next.js", "State Management (Redux/Zustand)", "Web Performance", "Testing (Jest/Cypress)"],
        "project_idea": "Build a responsive e-commerce dashboard with real-time updates.",
        "certification": "Meta Front-End Developer Professional Certificate"
    },
    "Full Stack Developer": {
        "skills_to_learn": ["System Architecture", "GraphQL", "Serverless", "Security Best Practices"],
        "project_idea": "Build a complete social media clone with real-time chat.",
        "certification": "Full Stack Web Development Bootcamp"
    },
    "DevOps Engineer": {
        "skills_to_learn": ["Infrastructure as Code", "Monitoring (Prometheus/Grafana)", "Security (DevSecOps)"],
        "project_idea": "Automate a deployment pipeline for a microservices app.",
        "certification": "Certified Kubernetes Administrator (CKA)"
    },
    "Machine Learning Engineer": {
        "skills_to_learn": ["MLOps", "Model Serving", "Distributed Training", "Feature Stores"],
        "project_idea": "Deploy a large language model API with monitoring.",
        "certification": "Google Professional Machine Learning Engineer"
    },
    "Mobile Developer": {
        "skills_to_learn": ["Cross-Platform Frameworks (Flutter/React Native)", "Mobile CI/CD", "App Store Optimization"],
        "project_idea": "Build a productivity app with offline capabilities and sync.",
        "certification": "Associate Android Developer / Apple Developer"
    },
    "QA Engineer": {
        "skills_to_learn": ["Performance Testing (JMeter)", "Security Testing", "CI/CD Integration"],
        "project_idea": "Build a robust automation framework for a web application.",
        "certification": "ISTQB Certified Tester"
    },
    "Product Manager": {
        "skills_to_learn": ["Data Analytics for PMs", "A/B Testing Strategies", "User Psychology", "Technical PM Skills"],
        "project_idea": "Create a comprehensive PRD and launch plan for a new feature.",
        "certification": "PMP or CSPO (Certified Scrum Product Owner)"
    },
    "UI/UX Designer": {
        "skills_to_learn": ["Interaction Design", "Accessibility (a11y)", "Design Systems"],
        "project_idea": "Redesign a complex dashboard for better usability.",
        "certification": "Google UX Design Professional Certificate"
    },
    "Cybersecurity Analyst": {
        "skills_to_learn": ["Ethical Hacking", "Cloud Security", "Incident Response"],
        "project_idea": "Set up a secure network lab and perform penetration testing.",
        "certification": "CompTIA Security+ or CISSP"
    },
    "Cloud Architect": {
        "skills_to_learn": ["Multi-Cloud Strategy", "Serverless Architecture", "Cost Optimization"],
        "project_idea": "Design a highly available, fault-tolerant cloud infrastructure.",
        "certification": "AWS Certified Solutions Architect - Professional"
    },
    "System Administrator": {
        "skills_to_learn": ["Cloud Administration", "Automation (Ansible/Terraform)", "Scripting (Python/Go)"],
        "project_idea": "Automate server provisioning and configuration management.",
        "certification": "Red Hat Certified System Administrator (RHCSA)"
    },
    "Network Engineer": {
        "skills_to_learn": ["SD-WAN", "Network Automation", "Cloud Networking"],
        "project_idea": "Design a secure, redundant network topology for a branch office.",
        "certification": "Cisco CCNP Enterprise"
    },
    "Business Analyst": {
        "skills_to_learn": ["Data Visualization (Tableau/PowerBI)", "SQL for Analysis", "Business Process Modeling"],
        "project_idea": "Analyze a business process and propose optimizations with data backing.",
        "certification": "CBAP (Certified Business Analysis Professional)"
    },
    "Sales Representative": {
        "skills_to_learn": ["Strategic Selling", "Social Selling (LinkedIn)", "Data-Driven Sales"],
        "project_idea": "Develop a comprehensive sales strategy for a new B2B product.",
        "certification": "HubSpot Inbound Sales Certification"
    },
    "Digital Marketer": {
        "skills_to_learn": ["Data Analytics", "Marketing Automation", "CRO (Conversion Rate Optimization)"],
        "project_idea": "Run a multi-channel marketing campaign and analyze ROI.",
        "certification": "Google Digital Garage or HubSpot Content Marketing"
    }
}
