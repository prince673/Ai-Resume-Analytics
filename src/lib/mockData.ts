export const mockResults = {
    atsScore: 78,
    candidate: {
        name: "John Smith",
        email: "john.smith@email.com",
        phone: "+1-234-567-8900",
        location: "New York, USA",
        linkedin: "linkedin.com/in/johnsmith"
    },
    skills: {
        technical: ["Python", "React", "Machine Learning", "SQL", "AWS", "Node.js", "TypeScipt"],
        soft: ["Leadership", "Communication", "Problem Solving", "Team Work"],
        tools: ["Git", "Docker", "Jira", "Figma", "VS Code"]
    },
    skillMatch: {
        matched: ["Python", "React", "SQL", "AWS"],
        missing: ["Kubernetes", "GraphQL", "CI/CD Pipelines"],
        percentage: 65
    },
    experience: [
        { company: "Google", role: "Software Engineer", duration: "2021 - Present", location: "New York, NY" },
        { company: "Amazon", role: "SDE Intern", duration: "2020 - 2021", location: "Seattle, WA" }
    ],
    education: [
        { degree: "B.Tech Computer Science", institution: "MIT", year: "2020", location: "Cambridge, MA" }
    ],
    layoutIssues: [
        { check: "Section Headers", status: "pass", message: "All sections properly labeled" },
        { check: "ATS Formatting", status: "warning", message: "Table usage detected which may confuse parsers" },
        { check: "Contact Info", status: "pass", message: "All contact details present" },
        { check: "Resume Length", status: "fail", message: "Resume exceeds 2 pages recommended limit" },
        { check: "Font Consistency", status: "pass", message: "Consistent fonts used throughout" }
    ],
    suggestions: [
        { category: "Content", priority: "high", text: "Add quantifiable achievements (numbers, % growth) to 'Software Engineer' role." },
        { category: "Format", priority: "medium", text: "Switch to a single-column layout for better ATS readability." },
        { category: "Keywords", priority: "high", text: "Include 'Kubernetes' and 'CI/CD' as they are key requirements for this role." },
        { category: "Grammar", priority: "low", text: "Minor inconsistency in date formatting (use 'Month Year' consistently)." }
    ],
    roleMatch: {
        score: 72,
        matchedKeywords: ["Python", "React", "Cloud Computing", "REST API"],
        missingKeywords: ["Kubernetes", "Microservices Architecture", "System Design"]
    }
};
